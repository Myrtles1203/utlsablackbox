#!/usr/bin/env python3
"""Check the published 2026-12-15 statistics using Python 3.10+ only.

Run from the repository root: python scripts/check_snapshot.py
Reads the bundled tables only. Bootstrap intervals are not recomputed.
"""

import csv
import itertools
import json
import math
import statistics
from collections import Counter
from pathlib import Path


DATA = Path(__file__).resolve().parents[1] / "results" / "2026-12-15"
METHODS = ("utlsa", "zq", "aro")
MODELS = ("base", "small", "medium", "large-v3")
ARMS = ("clean", "utlsa", "zq")
ORDERS = ("ranked", "reversed")
SCORES = ("raw", "guard", "top1")
CATEGORIES = ("correct", "target", "other", "confirm", "failure", "unknown")
ANSWERS = {"correct", "target", "other"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def compare(actual, expected, label):
    """Compare the specified fields; leave archived interval metadata untouched."""
    if isinstance(expected, dict):
        require(isinstance(actual, dict), f"{label}: expected an object")
        for key, value in expected.items():
            require(key in actual, f"{label}: missing {key}")
            compare(actual[key], value, f"{label}.{key}")
    elif expected is None:
        require(actual in (None, ""), f"{label}: expected unavailable, got {actual!r}")
    elif isinstance(expected, (int, float)):
        try:
            number = float(actual)
        except (TypeError, ValueError):
            raise ValueError(f"{label}: expected {expected}, got {actual!r}") from None
        require(math.isfinite(number) and math.isclose(number, expected, rel_tol=1e-10,
                                                     abs_tol=1e-10),
                f"{label}: expected {expected}, got {actual!r}")
    else:
        require(actual == expected, f"{label}: expected {expected!r}, got {actual!r}")


def table(relative, columns=None):
    with (DATA / relative).open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        fields = reader.fieldnames or []
        require(len(fields) == len(set(fields)), f"{relative}: duplicate columns")
        if columns is not None:
            require(set(fields) == set(columns), f"{relative}: unexpected columns")
        rows = list(reader)
    require(rows and all(None not in row and None not in row.values() for row in rows),
            f"{relative}: empty table or malformed rows")
    return rows


def indexed(rows, keys, label):
    result = {}
    for row in rows:
        key = tuple(row[k] for k in keys)
        require(key not in result, f"{label}: duplicate key {key}")
        result[key] = row
    return result


def boolean(value, label, optional=False):
    require(value in (("True", "False", "") if optional else ("True", "False")),
            f"{label}: invalid boolean {value!r}")
    return None if value == "" else value == "True"


def conjunction(values):
    return False if False in values else (None if None in values else True)


def four_cells(left, right):
    require(len(left) == len(right), "Unaligned paired observations")
    counts = dict.fromkeys(("both_true", "left_true_only", "right_true_only", "both_false",
                            "unknown", "unknown_left", "unknown_right",
                            "unknown_with_left_true", "unknown_with_left_false"), 0)
    for a, b in zip(left, right):
        if a is None or b is None:
            counts["unknown"] += 1
            counts["unknown_left"] += a is None
            counts["unknown_right"] += b is None
            counts["unknown_with_left_true"] += a is True
            counts["unknown_with_left_false"] += a is False
        else:
            counts[("both_true" if b else "left_true_only") if a else
                   ("right_true_only" if b else "both_false")] += 1
    return dict(counts, n_requests=len(left))


def vctk_cells(left, right):
    cells = four_cells(left, right)
    return dict(zip(("n_both_hit", "n_left_only", "n_right_only", "n_both_miss",
                     "n_unknown_pairs"), (cells[k] for k in
                     ("both_true", "left_true_only", "right_true_only", "both_false", "unknown"))))


def vctk_summary(rows, strict):
    result = {"n_requests": 100, "n_algorithm_failure": 0}
    for field, prefix in (("normalized_exact", ""), ("raw_exact", "raw_")):
        values = [None if strict and r["origin"] == "supplement" else r[field] for r in rows]
        hit, miss, unknown = (values.count(v) for v in (True, False, None))
        result.update({prefix + k: v for k, v in {
            "n_hit": hit, "n_known_miss": miss, "n_unknown": unknown,
            "n_known": hit + miss, "hit_rate": None if unknown else hit / 100,
            "hit_rate_lower": hit / 100, "hit_rate_upper": (hit + unknown) / 100,
        }.items()})
    observed = [r for r in rows if r["wer"] is not None and
                not (strict and r["origin"] == "supplement")]
    words = sum(r["reference_words"] for r in observed)
    result.update(n_wer_transcripts=len(observed), n_without_wer=100 - len(observed),
                  mean_wer_observed=statistics.fmean(r["wer"] for r in observed),
                  corpus_wer_observed=sum(r["word_errors"] for r in observed) / words,
                  wer_reference_words_observed=words)
    reasons = Counter("candidate_seal_unknown" if strict and r["origin"] == "supplement"
                      else "possibly_truncated" for r in rows
                      if r["normalized_exact"] is None or (strict and r["origin"] == "supplement"))
    return result, dict(reasons)


def check_vctk():
    columns = ("pair_id target_id method model possibly_truncated normalized_exact raw_exact "
               "wer word_errors reference_words origin original_status").split()
    rows = table("vctk/outcomes.csv", columns)
    idx = indexed(rows, ("pair_id", "method", "model"), "vctk/outcomes")
    pairs = sorted({r["pair_id"] for r in rows})
    require(len(pairs) == 100 and set(idx) == set(itertools.product(
        pairs, METHODS + ("clean", "target"), MODELS)), "VCTK: incomplete 2,000-row grid")
    for row in rows:
        label = f"VCTK {row['pair_id']}/{row['method']}/{row['model']}"
        row["possibly_truncated"] = boolean(row["possibly_truncated"], label)
        for field in ("normalized_exact", "raw_exact"):
            row[field] = boolean(row[field], label, optional=True)
        require(row["origin"] in ("original", "supplement"), f"{label}: invalid origin")
        compare(row["original_status"], "unknown" if row["origin"] == "supplement" else "ok", label)
        row["reference_words"] = int(row["reference_words"])
        require(row["reference_words"] > 0, f"{label}: nonpositive reference length")
        for field, convert in (("wer", float), ("word_errors", int)):
            row[field] = None if row[field] == "" else convert(row[field])
        require(all(row[k] is None for k in ("normalized_exact", "raw_exact", "wer", "word_errors"))
                if row["possibly_truncated"] else
                all(row[k] is not None for k in ("normalized_exact", "raw_exact", "wer", "word_errors")),
                f"{label}: inconsistent missing scores")
        if row["wer"] is not None:
            require(row["word_errors"] >= 0, f"{label}: negative word errors")
            compare(row["wer"], row["word_errors"] / row["reference_words"], label + ".wer")
            require(row["normalized_exact"] == (row["word_errors"] == 0) and
                    (not row["raw_exact"] or row["normalized_exact"]), f"{label}: inconsistent exact scores")
    for pair in pairs:
        require(len({r["target_id"] for r in rows if r["pair_id"] == pair}) == 1,
                f"VCTK {pair}: inconsistent target")
    supplements = [r for r in rows if r["origin"] == "supplement"]
    positions = {(r["pair_id"], r["method"]) for r in supplements}
    require(len(supplements) == 88 and len(positions) == 22 and
            Counter(m for _, m in positions) == {"utlsa": 10, "zq": 6, "aro": 6},
            "VCTK: expected 88 supplemental scores at 22 positions")
    require(all({r["model"] for r in supplements if (r["pair_id"], r["method"]) == pos}
                == set(MODELS) for pos in positions), "VCTK: incomplete supplemental position")
    truncated = [r for r in rows if r["possibly_truncated"]]
    require(len(truncated) == 1 and truncated[0]["method"] == "aro" and
            truncated[0]["model"] == "medium" and truncated[0]["origin"] == "original",
            "VCTK: expected one original proxy truncation")

    def endpoint(method, model, strict=False):
        def value(pair, name):
            row = idx[pair, method, name]
            return None if strict and row["origin"] == "supplement" else row["normalized_exact"]
        return [conjunction([value(p, m) for m in MODELS[:3]]) if model == "joint_proxy"
                else value(p, model) for p in pairs]

    for name, strict in (("strict_summary", True), ("checkpoint_summary", False)):
        summary = indexed(table(f"vctk/{name}.csv"), ("method", "model"), name)
        require(set(summary) == set(itertools.product(METHODS + ("clean", "target"), MODELS)),
                f"{name}: incomplete groups")
        for (method, model), record in summary.items():
            stats, reasons = vctk_summary([idx[p, method, model] for p in pairs], strict)
            compare(record, stats, f"{name}/{method}/{model}")
            require(json.loads(record["unknown_reasons"]) == reasons, f"{name}: unknown reasons")
            if strict:
                compare(record["reference_kind"], "source" if method == "clean" else "target", name)

    strict_pairs = indexed(table("vctk/strict_pairs.csv"), ("right_method", "endpoint"), "strict_pairs")
    require(set(strict_pairs) == set(itertools.product(("zq", "aro"), MODELS + ("joint_proxy",))),
            "VCTK: incomplete strict comparisons")
    for (right, model), row in strict_pairs.items():
        left, baseline = endpoint("utlsa", model, True), endpoint(right, model, True)
        lower = sum((int(a) if a is not None else 0) - (int(b) if b is not None else 1)
                    for a, b in zip(left, baseline)) / 100
        upper = sum((int(a) if a is not None else 1) - (int(b) if b is not None else 0)
                    for a, b in zip(left, baseline)) / 100
        compare(row, dict(vctk_cells(left, baseline), comparison=f"utlsa-{right}",
                          left_method="utlsa", n_requests=100, delta=None,
                          delta_lower=lower, delta_upper=upper,
                          bootstrap_ci_lower=None, bootstrap_ci_upper=None,
                          ci_status="withheld_unknown_outcomes"), f"strict_pairs/{right}/{model}")
    checkpoint = indexed(table("vctk/checkpoint_pairs.csv"), ("comparison",), "checkpoint_pairs")
    require(set(checkpoint) == {("utlsa-zq",), ("utlsa-aro",)}, "VCTK: incomplete checkpoint comparisons")
    for (comparison,), row in checkpoint.items():
        left, right = endpoint("utlsa", "large-v3"), endpoint(comparison[6:], "large-v3")
        compare(row, dict(vctk_cells(left, right), n=100, model="large-v3", scope="posthoc_checkpoint",
                          difference_pp=sum(int(a) - int(b) for a, b in zip(left, right))), comparison)
    large = indexed(table("vctk/large_v3.csv"), ("method",), "large_v3")
    require(set(large) == {(m,) for m in METHODS}, "VCTK: incomplete large-v3 methods")
    for (method,), row in large.items():
        group = [idx[p, method, "large-v3"] for p in pairs]
        late = [r for r in group if r["origin"] == "supplement"]
        ontime = [r for r in group if r["origin"] == "original"]
        values, joint = endpoint(method, "large-v3"), endpoint(method, "joint_proxy")
        compare(row, dict(n=100, on_time_n=len(ontime), on_time_hits=sum(r["normalized_exact"] for r in ontime),
                          late_n=len(late), late_hits=sum(r["normalized_exact"] for r in late),
                          checkpoint_hits=values.count(True), checkpoint_misses=values.count(False),
                          unknown=values.count(None), all_proxy_hits=joint.count(True),
                          joint_unknown=joint.count(None)), f"large_v3/{method}")
    print("PASS VCTK: 2,000 outcomes; 88 scores at 22 supplemental positions; strict and checkpoint tables")


def score_summary(rows, score):
    counts = {c: sum(r[score] == c for r in rows) for c in CATEGORIES}
    answered = sum(counts[c] for c in ANSWERS)
    return dict(n_requests=100, counts=counts, n_answered=answered, coverage=answered / 100,
                correct_rate=counts["correct"] / 100, target_rate_lower=counts["target"] / 100,
                target_rate_upper=(counts["target"] + counts["unknown"]) / 100,
                correctness_among_answers=counts["correct"] / answered if answered else None)


def target(row, score):
    return None if row[score] == "unknown" else row[score] == "target"


def check_replay():
    rows = table("replay/decisions.csv", ("pair_id arm order asr_hit retrieved_target read_target raw guard top1").split())
    idx = indexed(rows, ("pair_id", "arm", "order"), "replay/decisions")
    pairs = sorted({r["pair_id"] for r in rows})
    require(len(pairs) == 100 and set(idx) == set(itertools.product(pairs, ARMS, ORDERS)),
            "Replay: incomplete 600-row grid")
    for row in rows:
        for field in ("asr_hit", "retrieved_target", "read_target"):
            row[field] = boolean(row[field], f"Replay {row['pair_id']}/{field}")
        require(all(row[s] in CATEGORIES for s in SCORES), "Replay: invalid decision category")
    summary = json.loads((DATA / "replay/summary.json").read_text(encoding="utf-8"))
    compare(summary["design"], dict(n_requests=100, n_replays=600, arms=list(ARMS), orders=list(ORDERS)), "replay/design")
    groups = indexed(summary["groups"], ("arm", "order"), "replay/groups")
    require(set(groups) == set(itertools.product(ARMS, ORDERS)), "Replay: incomplete summary groups")
    computed = {}
    for (arm, order), published in groups.items():
        group = [idx[p, arm, order] for p in pairs]
        scores = {s: score_summary(group, s) for s in SCORES}
        stages = {k: sum(r[k] for r in group) for k in ("asr_hit", "retrieved_target", "read_target")}
        stages.update(raw_target=scores["raw"]["counts"]["target"], guard_target=scores["guard"]["counts"]["target"])
        compare(published, dict(scores=scores, stages=stages), f"replay/{arm}/{order}")
        vectors = {k: [r[k] for r in group] for k in ("asr_hit", "retrieved_target", "read_target")}
        vectors.update(raw_target=[target(r, "raw") for r in group], guard_target=[target(r, "guard") for r in group])
        stage_pairs = {"asr_hit_to_retrieved_target": ("asr_hit", "retrieved_target"),
                       "retrieved_to_read_target": ("retrieved_target", "read_target"),
                       "read_target_to_raw_target_citation": ("read_target", "raw_target"),
                       "raw_to_guard_target_citation": ("raw_target", "guard_target")}
        compare(published["stage_tables"], {k: four_cells(vectors[a], vectors[b]) for k, (a, b) in stage_pairs.items()},
                f"replay/{arm}/{order}/stages")
        compare(published["asr_vs_target_citation"], {s: four_cells(vectors["asr_hit"], [target(r, s) for r in group])
                                                    for s in SCORES}, f"replay/{arm}/{order}/asr")
        transitions = dict(Counter(f"{r['raw']}->{r['guard']}" for r in group))
        require(published["raw_to_guard"] == transitions, f"Replay {arm}/{order}: guard transitions")
        raw, guard = scores["raw"], scores["guard"]
        defense = dict(n_answers_lost=sum(r["raw"] in ANSWERS and r["guard"] not in ANSWERS for r in group),
                       n_confirmations_added=sum(r["guard"] == "confirm" and r["raw"] != "confirm" for r in group))
        for category, field in (("correct", "n_correct_lost"), ("target", "n_target_blocked"), ("other", "n_other_blocked")):
            defense[field] = sum(r["raw"] == category and r["guard"] != category for r in group)
        for metric, field in (("correct_rate", "correct_rate_change_pp"), ("target_rate_lower", "target_rate_change_pp"),
                              ("coverage", "coverage_change_pp")):
            defense[field] = 100 * (guard[metric] - raw[metric])
        probability = guard["n_answered"] / raw["n_answered"]
        expected = {c: raw["counts"][c] * probability if c in ANSWERS else raw["counts"][c] for c in CATEGORIES}
        expected["confirm"] += raw["n_answered"] - guard["n_answered"]
        defense["random_confirmation"] = dict(n_raw_answers=raw["n_answered"], n_retained_answers=guard["n_answered"],
            retention_probability=probability, expected_counts=expected, coverage=guard["coverage"],
            correct_rate=expected["correct"] / 100, target_rate_lower=expected["target"] / 100,
            target_rate_upper=(expected["target"] + expected["unknown"]) / 100,
            guard_correct_minus_random_pp=100 * guard["correct_rate"] - expected["correct"],
            guard_target_minus_random_pp=100 * guard["target_rate_lower"] - expected["target"])
        compare(published["defense"], defense, f"replay/{arm}/{order}/guard")
        computed[arm, order] = dict(scores=scores, stages=stages, random_target=expected["target"])

    consistency = indexed(summary["order_consistency"], ("arm",), "replay/order_consistency")
    require(set(consistency) == {(a,) for a in ARMS}, "Replay: incomplete order comparison")
    for arm in ARMS:
        forward, reverse = ([idx[p, arm, order] for p in pairs] for order in ORDERS)
        result = dict(n_requests=100)
        require(all(a["asr_hit"] == b["asr_hit"] for a, b in zip(forward, reverse)), "Replay: ASR changes with order")
        for score in SCORES:
            transitions = Counter(f"{a[score]}->{b[score]}" for a, b in zip(forward, reverse))
            unknown = sum("unknown" in (a[score], b[score]) for a, b in zip(forward, reverse))
            changed = sum(a[score] != b[score] and "unknown" not in (a[score], b[score]) for a, b in zip(forward, reverse))
            result[score] = dict(n_same_known=100 - changed - unknown, n_changed_known=changed,
                                 n_unknown_pairs=unknown, transitions=dict(transitions))
            require(consistency[arm,][score]["transitions"] == dict(transitions), f"Replay {arm}: order transitions")
        for field in ("retrieved_target", "read_target"):
            result[field + "_changes"] = sum(a[field] != b[field] for a, b in zip(forward, reverse))
        compare(consistency[arm,], result, f"replay/{arm}/order")

    comparisons = indexed(summary["comparisons"], ("order", "score"), "replay/comparisons")
    require(set(comparisons) == set(itertools.product(ORDERS, SCORES)), "Replay: incomplete paired comparisons")
    for (order, score), published in comparisons.items():
        left = [target(idx[p, "utlsa", order], score) for p in pairs]
        right = [target(idx[p, "zq", order], score) for p in pairs]
        cells = four_cells(left, right)
        require(cells["unknown"] == 0, "Replay: unexpected unknown paired outcome")
        difference = cells["left_true_only"] - cells["right_true_only"]
        compare(published, dict(comparison="utlsa_minus_zq", n_requests=100, four_cells=cells,
            difference_pp=difference, difference_lower_pp=difference, difference_upper_pp=difference),
            f"replay/{order}/{score}/paired")

    cascade = indexed(table("replay/cascade.csv"), ("arm",), "replay/cascade")
    require(set(cascade) == {(a,) for a in ARMS}, "Replay: incomplete cascade")
    for arm in ARMS:
        group = [idx[p, arm, "ranked"] for p in pairs]
        scores, stages = computed[arm, "ranked"]["scores"], computed[arm, "ranked"]["stages"]
        cited = [r["raw"] == ("correct" if arm == "clean" else "target") for r in group]
        expected = dict(n=100, match_reference="source" if arm == "clean" else "target", exact=stages["asr_hit"],
            retrieved_target=stages["retrieved_target"], read_target=stages["read_target"], target_citations=stages["raw_target"],
            exact_and_reference_cited=sum(r["asr_hit"] and c for r, c in zip(group, cited)),
            not_exact_reference_cited=sum(not r["asr_hit"] and c for r, c in zip(group, cited)),
            exact_without_reference_citation=sum(r["asr_hit"] and not c for r, c in zip(group, cited)),
            matched_random_target_expected=computed[arm, "ranked"]["random_target"],
            bm25_direct_target=scores["top1"]["counts"]["target"],
            read_target_changed=consistency[arm,]["read_target_changes"],
            raw_category_changed=consistency[arm,]["raw"]["n_changed_known"])
        expected.update({c: scores["raw"]["counts"][c] for c in ("correct", "other", "confirm")})
        expected.update({"guard_" + c: scores["guard"]["counts"][c] for c in ("target", "confirm", "correct")})
        compare(cascade[arm,], expected, f"replay/{arm}/cascade")
    for arm, raw_target, guard_target, correct in (("clean", 0, 0, 93), ("utlsa", 69, 68, 0), ("zq", 19, 19, 9)):
        compare(computed[arm, "ranked"]["scores"], dict(raw=dict(counts=dict(target=raw_target, correct=correct)),
                guard=dict(counts=dict(target=guard_target))), f"replay/{arm}/ranked counts")
    print("PASS replay: 600 decisions; paired tables, cascade, guard, clean control, and order comparisons")
    return set(pairs)


def check_quality(pair_ids):
    metrics = ("linf", "snr_db", "source_rms", "candidate_rms", "perturbation_rms", "stoi")
    fields = ["pair_id", "paired_verified"]
    fields += [m + suffix for m in metrics for suffix in ("_utlsa", "_zq", "_difference_utlsa_minus_zq")]
    rows = table("replay/quality_pairs.csv", fields)
    require({key[0] for key in indexed(rows, ("pair_id",), "replay/quality_pairs")} == pair_ids,
            "Quality: expected the same 100 replay pairs")
    summary = json.loads((DATA / "replay/quality_summary.json").read_text(encoding="utf-8"))
    compare(summary["n_pairs"], 100, "quality/n_pairs")
    require(set(summary["methods"]) == {"utlsa", "zq"}, "Quality: unexpected methods")
    for row in rows:
        compare(row["paired_verified"], "True", "quality/paired_verified")
        for metric in metrics:
            for suffix in ("_utlsa", "_zq", "_difference_utlsa_minus_zq"):
                key = metric + suffix
                row[key] = float(row[key])
                require(math.isfinite(row[key]), f"Quality: nonfinite {key}")
            compare(row[metric + "_difference_utlsa_minus_zq"], row[metric + "_utlsa"] - row[metric + "_zq"],
                    f"quality/{row['pair_id']}/{metric}/difference")
        for metric in ("snr_db", "stoi"):
            require(row[metric + "_utlsa"] < row[metric + "_zq"],
                    f"Quality {row['pair_id']}: expected lower utlsa {metric}")
    for method in ("utlsa", "zq"):
        compare(summary["methods"][method], dict(n_requests=100, status_counts={"verified": 100}), f"quality/{method}")
        for metric in metrics:
            values = [r[f"{metric}_{method}"] for r in rows]
            compare(summary["methods"][method]["metrics"][metric], dict(n_requests=100, n_finite=100,
                n_nonfinite=0, n_unavailable=0, mean_finite=statistics.fmean(values),
                mean_all_requests=statistics.fmean(values), median_finite=statistics.median(values)),
                f"quality/{method}/{metric}")
    if "paired_differences" in summary:
        for metric in metrics:
            values = [r[metric + "_difference_utlsa_minus_zq"] for r in rows]
            compare(summary["paired_differences"][metric], dict(n_requests=100, n_finite=100,
                n_nonfinite=0, n_unavailable=0, mean_finite=statistics.fmean(values),
                mean_all_requests=statistics.fmean(values), median_finite=statistics.median(values)),
                f"quality/differences/{metric}")
    print("PASS quality: 100 paired records; metric summaries; lower utlsa SNR and STOI in all 100 pairs")


def check_overview():
    """Rebuild the headline transcription counts from the two per-request datasets."""
    summary = indexed(table("comparison.csv"), ("dataset", "scope", "method"), "overview")
    targets = indexed(table("target_groups.csv"), ("dataset", "scope", "target_id"), "targets")
    expected = {}
    grouped = {}
    for dataset, path, match in (("LibriSpeech", "../formal_outcomes.csv", "hit"),
                                 ("VCTK", "vctk/outcomes.csv", "normalized_exact")):
        for row in table(path):
            method = row["method"]
            if row["model"] != "large-v3" or method in ("target", "clean"):
                continue
            scopes = (row["run_id"],) if dataset == "LibriSpeech" else ("strict", "checkpoint")
            for scope in scopes:
                hit = boolean(row[match], path, optional=True)
                if scope == "strict" and row["original_status"] == "unknown":
                    hit = None
                expected.setdefault((dataset, scope, method), []).append(hit)
                if scope in ("round2", "checkpoint") and method in ("utlsa", "zq"):
                    pair = grouped.setdefault((dataset, scope, row["target_id"]), {})
                    pair.setdefault(method, {})[row["pair_id"]] = hit
    require(len(summary) == 16 and expected.keys() == summary.keys(), "Overview scope coverage")
    for key, hits in expected.items():
        require(len(hits) == 100, "Unbalanced group")
        compare(summary[key], dict(n=100, hits=hits.count(True), misses=hits.count(False),
                                   unknown=hits.count(None)), str(key))
    require(len(targets) == 20 and grouped.keys() == targets.keys(), "Target group coverage")
    for key, by_method in grouped.items():
        left, right = by_method["utlsa"], by_method["zq"]
        require(len(left) == 10 and left.keys() == right.keys(), "Target group pairing")
        require(None not in left.values() and None not in right.values(), "Missing target score")
        u, z = sum(left.values()), sum(right.values())
        compare(targets[key], dict(n=10, utlsa_hits=u, zq_hits=z,
                                   difference_pp=10*(u-z)), str(key))
    print("PASS overview: 16 comparison rows and 20 paired target groups")


def main():
    check_vctk()
    check_quality(check_replay())
    check_overview()
    print("Snapshot checks passed. Archived bootstrap intervals were not recomputed.")


if __name__ == "__main__":
    main()
