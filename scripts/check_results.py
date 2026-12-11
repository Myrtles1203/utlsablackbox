#!/usr/bin/env python3
"""Recompute the public text statistics using the Python standard library."""
from __future__ import annotations

from collections import Counter, defaultdict
import csv
import hashlib
import json
import math
from pathlib import Path
import re
from statistics import median


ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "results"
MODELS = ("base", "small", "medium", "large-v3")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def document(path):
    return json.loads(path.read_text(encoding="utf-8"))


def csv_rows(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def boolean(value):
    require(value in ("True", "False", ""), "Invalid recorded boolean")
    return {"True": True, "False": False, "": None}[value]


def score(text, target):
    hyp = re.findall(r"[a-z0-9]+", text.lower())
    ref = re.findall(r"[a-z0-9]+", target.lower())
    require(bool(ref), "Empty reference")
    previous = list(range(len(hyp) + 1))
    for i, a in enumerate(ref, 1):
        current = [i]
        for j, b in enumerate(hyp, 1):
            current.append(min(previous[j] + 1, current[-1] + 1,
                               previous[j - 1] + (a != b)))
        previous = current
    return {"hit": hyp == ref, "raw": text == target, "edits": previous[-1],
            "words": len(ref), "wer": previous[-1] / len(ref)}


def identity(row):
    return row["run_id"], row["method"], row["pair_id"], row["model"]


def verify_files():
    inventory = document(ROOT / "PACKAGE_SHA256.json")["files"]
    for name, expected in inventory.items():
        rel = Path(name)
        require(not rel.is_absolute() and ".." not in rel.parts, "Unsafe inventory path")
        require(hashlib.sha256((ROOT / rel).read_bytes()).hexdigest() == expected,
                "File digest mismatch: " + name)
    actual = {str(p.relative_to(ROOT)) for p in ROOT.rglob("*") if p.is_file()
              and ".git" not in p.relative_to(ROOT).parts and "__pycache__" not in p.parts}
    require(actual == set(inventory) | {"PACKAGE_SHA256.json"}, "Unregistered/missing public files")
    for md in ROOT.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+)\)", md.read_text()):
            target = target.split("#", 1)[0]
            if not target or re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", target):
                continue
            resolved = (md.parent / target).resolve()
            require(resolved.is_relative_to(ROOT.resolve()) and resolved.exists(),
                    "Broken/unsafe document link: " + target)
    return len(inventory)


def verify():
    nfiles = verify_files()
    provenance = document(DATA / "provenance.json")
    inputs = document(DATA / "inputs.json")["records"]
    by_pair = {row["pair_id"]: row for row in inputs}
    require(len(inputs) == len(by_pair) == 100, "Expected 100 unique requests")
    require(len({row["speaker_id"] for row in inputs}) == 34, "Speaker count")
    require(len({row["target_id"] for row in inputs}) == 10, "Target count")
    expected = {(run, method, pid, model) for run, methods in provenance["rounds"].items()
                for method in methods for pid in by_pair for model in MODELS}
    saved_rows = csv_rows("formal_outcomes.csv")
    saved = {identity(row): row for row in saved_rows}
    require(len(saved_rows) == len(saved) == len(expected) == 4000 and set(saved) == expected,
            "Duplicate/missing formal outcomes")
    raw = [json.loads(line) for line in (DATA / "raw_readouts.jsonl").read_text().splitlines() if line.strip()]
    require(len(raw) == 4000, "Original readout count")
    seen = set()
    summaries = defaultdict(list)
    candidates = {}
    outcomes = defaultdict(dict)
    for row in raw:
        key = identity(row)
        require(key not in seen and key in expected, "Unexpected/duplicate raw readout")
        seen.add(key)
        require(row["status"] == "complete", "Incomplete raw readout")
        require(isinstance(row["text"], str) and type(row["possibly_truncated"]) is bool,
                "Raw text/truncation metadata")
        require(isinstance(row["token_ids"], list) and row["token_ids"] and
                all(type(token) is int and token >= 0 for token in row["token_ids"]), "Native token IDs")
        reference = by_pair[row["pair_id"]]
        observed = score(row["text"], reference["target_text"])
        hit = None if row["possibly_truncated"] else observed["hit"]
        exported = saved[key]
        require(exported["text"] == row["text"] and exported["target_text"] == reference["target_text"],
                "Text/reference mismatch")
        require(exported["speaker_id"] == str(reference["speaker_id"]) and
                exported["target_id"] == reference["target_id"], "Request identity mismatch")
        require(boolean(exported["hit"]) is hit and
                boolean(exported["raw_exact_hit"]) is (None if hit is None else observed["raw"]),
                "Formal success mismatch")
        require(boolean(exported["possibly_truncated"]) is row["possibly_truncated"] and
                boolean(exported["observed_word_exact"]) is observed["hit"], "Observed flags")
        require(int(exported["target_edits"]) == observed["edits"] and
                int(exported["target_words"]) == observed["words"] and
                math.isclose(float(exported["observed_target_wer"]), observed["wer"], abs_tol=1e-12),
                "Per-request WER mismatch")
        candidate = key[:3]
        sha = row["candidate_sha256"]
        require(re.fullmatch(r"[0-9a-f]{64}", sha) and exported["candidate_sha256"] == sha,
                "Candidate fingerprint")
        require(candidates.setdefault(candidate, sha) == sha, "Candidate changed across models")
        summaries[key[0], key[1], key[3]].append((hit, observed))
        if key[3] in MODELS[:3]:
            outcomes[candidate][key[3]] = hit
    require(seen == expected and len(candidates) == 1000, "Coverage mismatch")
    recorded_metrics = csv_rows("model_metrics.csv")
    metric_keys = set()
    for row in recorded_metrics:
        key = row["run_id"], row["method"], row["model"]
        require(key not in metric_keys and key in summaries, "Metric identity")
        metric_keys.add(key)
        values = summaries[key]
        hits = sum(hit is True for hit, _ in values)
        misses = sum(hit is False for hit, _ in values)
        unknown = sum(hit is None for hit, _ in values)
        known = [observed for hit, observed in values if hit is not None]
        integer_fields = {"n": len(values), "known_hits": hits, "known_misses": misses,
                          "unknown": unknown, "wer_n": len(known),
                          "raw_exact_hits": sum(x["raw"] for x in known),
                          "target_edits": sum(x["edits"] for x in known),
                          "target_words": sum(x["words"] for x in known)}
        require(len(values) == 100 and all(int(row[k]) == v for k, v in integer_fields.items()),
                "Aggregate count mismatch")
        float_fields = {"rate_lower": hits / 100, "rate_upper": (hits + unknown) / 100,
                        "mean_target_wer": sum(x["wer"] for x in known) / len(known),
                        "pooled_target_wer": integer_fields["target_edits"] / integer_fields["target_words"]}
        require(all(math.isclose(float(row[k]), v, abs_tol=1e-12) for k, v in float_fields.items()),
                "Aggregate rate/WER mismatch")
    require(len(metric_keys) == len(recorded_metrics) == 40 and metric_keys == set(summaries), "Metric coverage")
    ensemble_counts = defaultdict(Counter)
    details = csv_rows("proxy_ensemble_per_pair.csv")
    require(len(details) == 1000, "Proxy detail count")
    seen_proxy = set()
    for row in details:
        key = row["run_id"], row["method"], row["pair_id"]
        require(key not in seen_proxy and key in outcomes, "Proxy detail identity")
        seen_proxy.add(key)
        values = outcomes[key]
        require(set(values) == set(MODELS[:3]), "Missing proxy readout")
        for model, value in values.items():
            require(boolean(row[model]) is value, "Proxy readout mismatch")
        all_hit = True if all(v is True for v in values.values()) else False if any(v is False for v in values.values()) else None
        any_hit = True if any(v is True for v in values.values()) else False if all(v is False for v in values.values()) else None
        require(boolean(row["all_three_hit"]) is all_hit and boolean(row["at_least_one_hit"]) is any_hit,
                "Proxy ensemble outcome")
        require(int(row["known_proxy_hits"]) == sum(v is True for v in values.values()) and
                int(row["unknown_proxy_readouts"]) == sum(v is None for v in values.values()), "Proxy detail count")
        count = ensemble_counts[key[:2]]
        count["n"] += 1
        for label, outcome in (("all_three", all_hit), ("at_least_one", any_hit)):
            count[label + ("_hit" if outcome is True else "_miss" if outcome is False else "_unknown")] += 1
    ensembles = csv_rows("proxy_ensemble_metrics.csv")
    require(len(ensembles) == 10 and len({(r["run_id"], r["method"]) for r in ensembles}) == 10, "Proxy summary count")
    for row in ensembles:
        expected_count = ensemble_counts[row["run_id"], row["method"]]
        for key in ("n", "all_three_hit", "all_three_miss", "all_three_unknown",
                    "at_least_one_hit", "at_least_one_miss", "at_least_one_unknown"):
            require(int(row[key]) == expected_count[key], "Proxy summary mismatch")
    waves = csv_rows("waveform_verification.csv")
    wave_keys = set()
    for row in waves:
        key = row["run_id"], row["method"], row["pair_id"]
        require(key not in wave_keys and candidates[key] == row["candidate_sha256"], "Waveform record identity")
        wave_keys.add(key)
        snr = 10 * math.log10(float(row["signal_energy_float64"]) / float(row["noise_energy_float64"]))
        require(math.isclose(snr, float(row["snr_db_recomputed"]), abs_tol=1e-10) and
                abs(snr - float(row["snr_db_recorded"])) < 1e-4, "Stored SNR/energy mismatch")
        require(float(row["linf_recomputed"]) <= .05 + 1e-7, "Recorded amplitude constraint")
    require(wave_keys == set(candidates), "Waveform record coverage")
    generation = csv_rows("generation_metrics.csv")
    require(len(generation) == 10 and {(r["run_id"], r["method"]) for r in generation} == set(ensemble_counts),
            "Generation summary coverage")
    for row in generation:
        require(int(row["n"]) == int(row["generation_complete"]) == 100 and int(row["algorithm_failures"]) == 0,
                "Generation count mismatch")
        matched = [w for w in waves if (w["run_id"], w["method"]) == (row["run_id"], row["method"])]
        require(math.isclose(sum(float(w["snr_db_recorded"]) for w in matched) / 100,
                             float(row["mean_snr_db"]), abs_tol=1e-10), "Mean SNR mismatch")
        require(math.isclose(median(float(w["snr_db_recorded"]) for w in matched),
                             float(row["median_snr_db"]), abs_tol=1e-10), "Median SNR mismatch")
    jobs = csv_rows("job_costs.csv")
    resources = csv_rows("resource_summary.csv")
    require(len(jobs) == 621 and len(resources) == 3 and
            {r["run_id"] for r in resources} == set(provenance["rounds"]), "Worker accounting coverage")
    for row in resources:
        matched = [job for job in jobs if job["run_id"] == row["run_id"]]
        require(int(row["jobs"]) == len(matched), "Worker accounting count")
        for field in ("gpu_associated_seconds", "cpu_user_seconds", "cpu_system_seconds"):
            total = sum(float(job[field]) for job in matched)
            target = "total_worker_gpu_hours" if field == "gpu_associated_seconds" else field
            require(math.isclose(total / (3600 if field == "gpu_associated_seconds" else 1),
                                 float(row[target]), abs_tol=1e-8), "Worker accounting sum")
    return {"status": "PASS", "files_SHA256_verified": nfiles, "formal_readouts_recomputed": len(raw),
            "formal_candidates": len(candidates), "method_model_summaries": len(summaries),
            "proxy_ensemble_summaries": len(ensembles), "stored_waveform_energy_records": len(waves),
            "unknown_formal_readouts": sum(boolean(r["hit"]) is None for r in saved_rows),
            "worker_accounting_rows": len(jobs),
            "new_model_calls": 0}


if __name__ == "__main__":
    print(json.dumps(verify(), ensure_ascii=False, indent=2))
