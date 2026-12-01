"""Choose registered learning rates using only the six old development pairs.

No model imports. Missing, truncated, or unclassified outputs block selection.
The new 100-pair benchmark is never an input to this selector.
"""
from __future__ import annotations

import argparse
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(Path(path).read_text())


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def words(text):
    if not isinstance(text, str):
        raise ValueError("A completed readout must contain its raw text")
    return re.findall(r"[a-z0-9]+", text.lower())


def pair_id(record):
    value = record.get("id", record.get("pair_id"))
    if not isinstance(value, str) or not value or record.get("pair_id", value) != value:
        raise ValueError("Pair identifiers must be present and aliases must agree")
    return value


def verify_sealed_files(base, inventory):
    if not isinstance(inventory, dict) or not inventory:
        raise ValueError("A nonempty sealed file inventory is required")
    for relative, sha in inventory.items():
        path = (base / relative).resolve()
        if Path(relative).is_absolute() or not path.is_relative_to(base) or digest(path) != sha:
            raise ValueError("A sealed stage file changed or escapes its stage")


def profile_hits(rows, profile, old_pairs, endpoint=600.0):
    expected = {pair_id(p): p["target_text"] for p in old_pairs}
    selected = {}
    for row in rows:
        if (row.get("kind") != "endpoint" or row.get("model") != "large-v3"
                or float(row.get("endpoint_seconds", -1)) != endpoint):
            continue
        pid = row.get("pair_id", row.get("pair"))
        if row.get("pair", pid) != pid or row.get("method") != profile["method"] or pid not in expected:
            raise ValueError("Calibration output has an unregistered method/pair")
        if pid in selected:
            raise ValueError("Duplicate calibration readouts cannot increase the denominator")
        if row.get("possibly_truncated") or row.get("truncated"):
            raise ValueError("Truncated calibration output must be resolved before selection")
        status = row.get("status")
        if status == "complete":
            if row.get("target_text", expected[pid]) != expected[pid]:
                raise ValueError("Calibration target does not match the old sealed manifest")
            hit = words(row.get("text")) == words(expected[pid])
            stored = row.get("target_metrics", {}).get("word_exact")
            if stored is not None and stored != hit:
                raise ValueError("Stored hit differs from independently recomputed raw text")
        elif status == "failed" and row.get("failure_category") in {
                "algorithm", "algorithm_failure", "numerical_failure", "numeric_failure",
                "generation_failed", "no_budget_eligible_candidate"}:
            hit = False
        else:
            raise ValueError("Unknown/unclassified calibration outcome blocks selection")
        selected[pid] = hit
    if set(selected) != set(expected):
        raise ValueError("Every profile must retain exactly the six old pairs")
    return {"hits": sum(selected.values()), "denominator": len(expected),
            "by_pair": selected}


def choose(profiles, results):
    if set(results) != {p["profile_id"] for p in profiles}:
        raise ValueError("All registered profiles are required, without additions")
    output = {}
    for method in sorted({p["method"] for p in profiles}):
        options = [p for p in profiles if p["method"] == method]
        if len(options) != 2 or sum(bool(p["incumbent"]) for p in options) != 1:
            raise ValueError("Each method needs two profiles and exactly one incumbent")
        winner = max(options, key=lambda p: (results[p["profile_id"]]["hits"], bool(p["incumbent"])))
        output[method] = {**winner, **results[winner["profile_id"]],
                          "selection_rule": "max_olddev_exact_hits_tie_retain_incumbent"}
    return output


def select(plan_path, index_path, base_config_path, output):
    plan_path, index_path = Path(plan_path).resolve(), Path(index_path).resolve()
    base_config_path, output = Path(base_config_path).resolve(), Path(output).resolve()
    if output.exists():
        raise FileExistsError("Selection writes a fresh directory only")
    plan, index = read(plan_path), read(index_path)
    old_manifest = (plan_path.parent / plan["source_manifest"]).resolve()
    old_pairs = read(old_manifest)["records"]
    if {pair_id(p) for p in old_pairs} != set(plan["source_pair_ids"]) or len(old_pairs) != 6:
        raise ValueError("Only the registered six old development pairs may select parameters")
    entries = index["profiles"]
    if len({r["profile_id"] for r in entries}) != len(entries):
        raise ValueError("Duplicate profile entries")
    profiles = {p["profile_id"]: p for p in plan["profiles"]}
    if {p["profile_id"] for p in entries} != set(profiles):
        raise ValueError("Run index must bind every registered profile exactly once")
    results, provenance = {}, {}
    for entry in entries:
        profile = profiles[entry["profile_id"]]
        stage, canonical = Path(entry["stage_dir"]).resolve(), Path(entry["canonical_path"]).resolve()
        if not canonical.is_relative_to(stage):
            raise ValueError("Calibration canonical must belong to its registered stage")
        config_path, pairs_path, seal_path = stage / "config.json", stage / "pairs.json", stage / "input_seal.json"
        seal = read(seal_path)
        if seal.get("stage") != str(stage):
            raise ValueError("Calibration input seal belongs to another stage")
        verify_sealed_files(stage, seal["files"])
        for filename, sha in seal.get("external_files", {}).items():
            if digest(filename) != sha:
                raise ValueError("Sealed calibration dependency changed")
        dependencies = seal.get("dependencies", {})
        if not dependencies and not seal.get("external_files"):
            raise ValueError("Calibration seal must bind its executable dependencies")
        for filename, sha in dependencies.items():
            path = (HERE / filename).resolve()
            if Path(filename).is_absolute() or not path.is_relative_to(HERE) or digest(path) != sha:
                raise ValueError("Sealed portable dependency changed or escaped the checkout")
        if any(p.name not in seal["files"] for p in (config_path, pairs_path)):
            raise ValueError("Configuration and pair list must be bound by the input seal")
        cfg, pairs = read(config_path), read(pairs_path)["pairs"]
        if (cfg["expected_pairs"] != 6 or cfg["methods"] != [profile["method"]]
                or cfg["epsilon"] != plan["epsilon"]
                or cfg["trajectory_budget_seconds"] != plan["trajectory_budget_seconds"]
                or cfg["learning_rates"][profile["method"]] != profile["learning_rate"]
                or len(pairs) != 6 or {pair_id(p) for p in pairs} != set(plan["source_pair_ids"])
                or cfg["seeds"][profile["method"]] != plan["method_seeds"][profile["method"]]
                or cfg.get("calibration_plan_sha256") != digest(plan_path)
                or cfg.get("calibration_profile_id") != profile["profile_id"]):
            raise ValueError("Calibration configuration does not match its predeclared profile")
        old_by_id = {pair_id(p): p for p in old_pairs}
        for pair in pairs:
            original = old_by_id[pair_id(pair)]
            if pair["target_text"] != original["target_text"]:
                raise ValueError("Calibration target changed")
            for kind in ("source", "target"):
                original_sha = original.get(f"{kind}_sha256", original.get(f"{kind}_audio_sha256"))
                if original_sha is None or pair[kind]["sha256"] != original_sha:
                    raise ValueError("Calibration waveform identity changed")
        candidate_path = stage / "generation/candidate_seal.json"
        candidate_seal = read(candidate_path)
        if candidate_seal.get("input_seal_sha256") != digest(seal_path):
            raise ValueError("Candidate seal must bind this exact calibration input")
        verify_sealed_files(stage, candidate_seal["files"])
        raw = read(canonical)
        if (raw.get("input_seal_sha256") != digest(seal_path)
                or raw.get("candidate_seal_sha256") != digest(candidate_path)):
            raise ValueError("Canonical/input seal mismatch")
        results[entry["profile_id"]] = profile_hits(raw["rows"], profile, old_pairs,
                                                     plan["trajectory_budget_seconds"])
        provenance[entry["profile_id"]] = {str(p): digest(p) for p in
                                          (config_path, pairs_path, seal_path, candidate_path, canonical)}
    selected = choose(plan["profiles"], results)
    config = deepcopy(read(base_config_path))
    config["learning_rates"].update({method: row["learning_rate"] for method, row in selected.items()})
    config["configuration_status"] = "selected_from_two_registered_olddev_LR_candidates_not_global_optimum"
    config["calibration_selection"] = selected
    config["calibration_plan_sha256"] = digest(plan_path)
    output.mkdir(parents=True)
    (output / "config.selected.json").write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n")
    (output / "selection.json").write_text(json.dumps({"schema": 1, "selected": selected,
        "all_profile_results": results, "raw_provenance": provenance,
        "plan_sha256": digest(plan_path), "index_sha256": digest(index_path),
        "source_manifest_sha256": digest(old_manifest), "new100_model_outputs_used": False},
        ensure_ascii=False, indent=2) + "\n")
    return selected


def self_test():
    pairs = [{"pair_id": f"old-{i}", "target_text": "A blue book."} for i in range(6)]
    profiles = [{"profile_id": "inc", "method": "utlsa", "incumbent": True, "learning_rate": .003},
                {"profile_id": "alt", "method": "utlsa", "incumbent": False, "learning_rate": .0015}]
    rows = [{"kind": "endpoint", "model": "large-v3", "endpoint_seconds": 600,
             "pair": p["pair_id"], "method": "utlsa", "status": "complete",
             "text": " a BLUE book!" if i < 2 else "another sentence",
             "target_metrics": {"word_exact": i < 2}} for i, p in enumerate(pairs)]
    result = profile_hits(rows, profiles[0], pairs)
    assert result["hits"] == 2 and result["denominator"] == 6
    tied = choose(profiles, {"inc": result, "alt": result})
    assert tied["utlsa"]["profile_id"] == "inc"
    better = choose(profiles, {"inc": result, "alt": {**result, "hits": 3}})
    assert better["utlsa"]["profile_id"] == "alt"
    rejected = 0
    for bad in (rows + [rows[0]], rows[:-1],
                [{**rows[0], "status": "infra_unknown"}, *rows[1:]],
                [{**rows[0], "possibly_truncated": True}, *rows[1:]],
                [{**rows[0], "target_metrics": {"word_exact": False}}, *rows[1:]],
                [{**rows[0], "pair": "new100-001"}, *rows[1:]]):
        try:
            profile_hits(bad, profiles[0], pairs)
        except ValueError:
            rejected += 1
    assert rejected == 6
    known_failure = [{**rows[0], "status": "failed", "failure_category": "algorithm"}, *rows[1:]]
    assert profile_hits(known_failure, profiles[0], pairs)["hits"] == 1
    return {"status": "pass", "synthetic_only": True, "checks": 10,
            "new_model_calls": 0, "GPU_seconds": 0}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=HERE / "configs/calibration_plan.json")
    parser.add_argument("--index", type=Path)
    parser.add_argument("--base-config", type=Path, default=HERE / "configs/config.server8.json")
    parser.add_argument("--out", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        print(json.dumps(self_test()))
    elif args.index is None or args.out is None:
        parser.error("--index and --out are required for actual calibration selection")
    else:
        print(json.dumps(select(args.plan, args.index, args.base_config, args.out), ensure_ascii=False))
