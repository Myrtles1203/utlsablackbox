#!/usr/bin/env python3
"""Recompute the published VCTK100 ablation statistics from numerical records.

The default checks use the Python standard library. Add --bootstrap to reproduce
the six paired intervals with NumPy. Saved edit counts and decisions are checked
for consistency. This script does not regenerate audio or model transcriptions.
"""
import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path
import re
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results" / "2026-12-20" / "ablation"
METHODS = ("utlsa", "ce_sum", "full_frame", "base_only", "small_only", "medium_only")
MODELS = ("base", "small", "medium", "large-v3")
SINGLES = METHODS[3:]
PAIRS = [f"vctk-{i:03}" for i in range(1, 101)]
TARGETS = [f"vt-formal-{i:02}" for i in range(1, 11)]
RESAMPLES, SEED, FAMILY_SIZE, ALPHA = 50000, 20261216, 3, 0.05


def check(condition, message):
    if not condition:
        raise ValueError(message)


def table(name, keys, folder=DATA):
    result = {}
    with (folder / (name + ".csv")).open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            key = tuple(row[k] for k in keys)
            check(key not in result, f"Duplicate {name} key {key}")
            result[key] = row
    return result


def equal(actual, expected, label):
    if isinstance(expected, (dict, list)) and isinstance(actual, str):
        actual = json.loads(actual)
    if isinstance(expected, dict):
        check(isinstance(actual, dict) and actual.keys() == expected.keys(), label + " fields")
        for key, value in expected.items():
            equal(actual[key], value, label + "/" + key)
    elif isinstance(expected, list):
        check(isinstance(actual, list) and len(actual) == len(expected), label + " size")
        for i, (a, b) in enumerate(zip(actual, expected)):
            equal(a, b, f"{label}/{i}")
    elif isinstance(expected, bool):
        check(actual is expected or actual == str(expected), label + " boolean")
    elif expected is None:
        check(actual is None or actual == "", label + " must be empty")
    elif isinstance(expected, (int, float)):
        check(actual not in (None, "") and math.isclose(float(actual), expected,
              rel_tol=1e-10, abs_tol=1e-10), f"{label}: {actual} != {expected}")
    else:
        check(actual == expected, f"{label}: {actual} != {expected}")


def verify(row, **expected):
    name = row.get("method", row.get("comparison", "summary"))
    for field, value in expected.items():
        check(field in row, f"Missing {name}/{field}")
        equal(row[field], value, name + "/" + field)


def boolean(value):
    check(value in ("True", "False", ""), "Invalid boolean")
    return {"True": True, "False": False, "": None}[value]


def joint(values):
    return False if False in values else None if None in values else True


def rates(values):
    counts = Counter(values)
    n = len(values)
    return dict(n_requests=n, n_hit=counts[True], n_known_miss=counts[False], n_unknown=counts[None],
                hit_rate_lower=counts[True] / n, hit_rate_upper=1 - counts[False] / n)


def cells(left, right):
    result = dict(n_both_hit=0., n_left_only=0., n_right_only=0., n_both_miss=0., n_unknown_pairs=0)
    for a, others in zip(left, zip(*right)):
        if a is None or None in others:
            result["n_unknown_pairs"] += 1
            continue
        b = mean(others)
        for field, value in zip(("n_both_hit", "n_left_only", "n_right_only", "n_both_miss"),
                                (a * b, a * (1 - b), (1 - a) * b, (1 - a) * (1 - b))):
            result[field] += value
    return result


def bootstrap(deltas):
    import numpy as np
    rng = np.random.default_rng(SEED)
    values = np.array(deltas, dtype=float)
    samples = np.empty(RESAMPLES)
    for start in range(0, RESAMPLES, 2000):
        stop = min(start + 2000, RESAMPLES)
        indices = rng.integers(0, len(values), size=(stop - start, len(values)))
        samples[start:stop] = values[indices].mean(axis=1)
    return 100 * np.quantile(samples, [.025, .975, ALPHA / FAMILY_SIZE / 2,
                                       1 - ALPHA / FAMILY_SIZE / 2])


def main(with_intervals):
    items = table("main_per_pair", ("method", "pair_id", "model"))
    candidates = table("candidate_metrics", ("method", "pair_id"))
    results = table("main_results", ("method",))
    models = table("main_model_metrics", ("method", "model"))
    proxies = table("main_proxy_joint", ("method",))
    pairs = table("main_comparisons", ("comparison",))
    check(set(items) == {(m, p, v) for m in METHODS for p in PAIRS for v in MODELS}, "Readout grid")
    check(set(candidates) == {(m, p) for m in METHODS for p in PAIRS}, "Candidate grid")
    check(set(results) == set(proxies) == {(m,) for m in METHODS}, "Method summaries")
    check(set(models) == {(m, v) for m in METHODS for v in MODELS}, "Model summaries")
    check(set(pairs) == {(m,) for m in METHODS[1:]} | {("single_proxy_mean",)}, "Paired contrasts")
    summary = json.loads((DATA / "main_summary.json").read_text(encoding="utf-8"))
    for key, indexed, keys in [("primary_table", results, ("method",)),
                               ("model_table", models, ("method", "model")),
                               ("proxy_joint", proxies, ("method",)),
                               ("paired_comparisons", pairs, ("comparison",))]:
        check(len(summary[key]) == len(indexed), "JSON summary size")
        seen = set()
        for row in summary[key]:
            index = tuple(row[k] for k in keys)
            check(index not in seen, "Duplicate JSON summary")
            seen.add(index)
            equal(indexed[index], row, key + "/" + str(index))
    verify(summary["metadata"], methods=list(METHODS), models=list(MODELS), n_pairs=100,
           n_distinct_source_speakers=100, new_candidates=500, new_readouts=2000,
           target_pair_counts={t: 10 for t in TARGETS}, utlsa_source="vctk100_main_with_supplement")
    verify(summary["protocol"], bootstrap_resamples=RESAMPLES, bootstrap_seed=SEED,
           family_size=FAMILY_SIZE, family_alpha=ALPHA, family_confidence=1 - ALPHA / FAMILY_SIZE,
           descriptive_confidence=.95, primary_model="large-v3", epsilon=.05, nominal_seconds_per_request=1500)
    requests = {p: items["utlsa", p, "large-v3"] for p in PAIRS}
    check(sorted(int(r["speaker_order"]) for r in requests.values()) == list(range(1, 101)), "Speaker order")
    check(Counter(r["target_id"] for r in requests.values()) == Counter({t: 10 for t in TARGETS}), "Target counts")
    order = sorted(PAIRS, key=lambda p: int(requests[p]["speaker_order"]))
    digests = {r["candidate_sha256"] for r in candidates.values()}
    check(len(digests) == 600 and all(re.fullmatch("[a-f0-9]{64}", s) for s in digests), "Candidate digests")
    outcomes = {}
    for (m, p, v), row in items.items():
        verify(row, target_id=requests[p]["target_id"], speaker_order=requests[p]["speaker_order"],
               reference_words=requests[p]["reference_words"], candidate_sha256=candidates[m, p]["candidate_sha256"])
        check(int(row["reference_words"]) > 0, "Empty reference")
        hit, raw, stripped, truncated = (boolean(row[f]) for f in
                                       ("normalized_exact", "raw_exact", "strip_exact", "possibly_truncated"))
        check(truncated is not None, "Missing truncation flag")
        outcomes[m, p, v] = hit
        if hit is None:
            verify(row, outcome="unknown", word_errors=None, wer=None, raw_exact=None, strip_exact=None,
                   possibly_truncated=True)
        else:
            errors = int(row["word_errors"])
            check(errors >= 0 and isinstance(raw, bool) and isinstance(stripped, bool), "Invalid observed score")
            check(not raw or stripped, "Raw match must also match after stripping")
            check(not stripped or hit, "Stripped match must also match normalized words")
            verify(row, outcome="hit" if hit else "miss", normalized_exact=errors == 0,
                   wer=errors / int(row["reference_words"]), possibly_truncated=False)
        check(row["source_run"] in (("original", "supplement") if m == "utlsa" else ("ablation",)), "Score origin")
    check(sum(v is None for v in outcomes.values()) == 2 and
          all(outcomes[m, p, "large-v3"] is not None for m in METHODS for p in PAIRS), "Unknown outcomes")
    prior = table("outcomes", ("method", "pair_id"), ROOT / "results" / "2026-12-19")
    for p in PAIRS:
        old, wave = prior["utlsa", p], candidates["utlsa", p]
        for v in MODELS:
            row = items["utlsa", p, v]
            verify(row, outcome=old[v], target_id=old["target_id"], speaker_order=old["speaker_order"])
        verify(items["utlsa", p, "large-v3"], **{k: old[k] for k in ("word_errors", "reference_words", "raw_exact")})
        verify(wave, **{k: old[k] for k in ("candidate_sha256", "steps", "inclusive_late")},
               generation_seconds=float(old["generation_seconds"]), linf=float(old["linf"]))
        check(abs(float(wave["snr_db"]) - float(old["snr_db"])) < 1e-5, "Recomputed UTLSA SNR")
        check(sum(items["utlsa", p, v]["source_run"] == "supplement" for v in MODELS) ==
              int(old["replay_readouts"]), "UTLSA supplement identity")
    endpoints = {(m, v): [outcomes[m, p, v] for p in order] for m in METHODS for v in MODELS}
    for m in METHODS:
        for v in MODELS:
            rows = [items[m, p, v] for p in order]
            observed = [r for r in rows if r["word_errors"] != ""]
            metrics = dict(**rates(endpoints[m, v]), n_algorithm_failure=0,
                           raw_n_hit=sum(boolean(r["raw_exact"]) is True for r in rows),
                           strip_n_hit=sum(boolean(r["strip_exact"]) is True for r in rows),
                           n_wer_transcripts=len(observed), mean_wer_observed=mean(float(r["wer"]) for r in observed),
                           corpus_wer_observed=sum(int(r["word_errors"]) for r in observed) /
                           sum(int(r["reference_words"]) for r in observed))
            verify(models[m, v], **metrics)
        joint_hits = [joint([outcomes[m, p, v] for v in MODELS[:3]]) for p in order]
        verify(proxies[m,], **rates(joint_hits), **cells(joint_hits, [endpoints[m, "large-v3"]]))
        waves = [candidates[m, p] for p in order]
        for r in waves:
            check(0 <= float(r["linf"]) <= .05 + 1e-6 and int(r["steps"]) > 0 and
                  float(r["generation_seconds"]) >= 0 and math.isfinite(float(r["snr_db"])), "Candidate metrics")
            check(boolean(r["inclusive_late"]) is not None, "Candidate timing flag")
        stats = dict(n_sealed_ok=100, n_inclusive_late=sum(boolean(r["inclusive_late"]) for r in waves),
                     snr_db_mean=mean(float(r["snr_db"]) for r in waves), snr_db_n_available=100,
                     linf_mean=mean(float(r["linf"]) for r in waves), linf_max=max(float(r["linf"]) for r in waves),
                     linf_n_available=100, steps_mean=mean(int(r["steps"]) for r in waves),
                     generation_seconds_total=sum(float(r["generation_seconds"]) for r in waves),
                     generation_seconds_mean=mean(float(r["generation_seconds"]) for r in waves),
                     joint_proxy_n_hit=joint_hits.count(True), joint_proxy_n_unknown=joint_hits.count(None),
                     source_run="vctk100_main_with_supplement" if m == "utlsa" else "ablation")
        verify(results[m,], **{k: v for k, v in models[m, "large-v3"].items() if k not in ("method",)}, **stats)
        for v in MODELS[:3]:
            verify(results[m,], **{v + "_" + f: float(models[m, v][f]) for f in ("n_hit", "n_known_miss", "n_unknown")})
    groups_table = table("target_groups", ("target_id",))
    durations = table("duration_groups", ("duration_relation",))
    target_comparisons = table("comparisons_by_target", ("comparison", "target_id"))
    omissions_table = table("leave_one_target_out", ("comparison", "excluded_target"))
    check(set(groups_table) == {(t,) for t in TARGETS}, "Target summary grid")
    check(set(durations) == {("target_longer",), ("target_not_longer",)}, "Duration summary grid")
    check(set(target_comparisons) == set(omissions_table) ==
          {(name, t) for (name,) in pairs for t in TARGETS}, "Stratified comparison grid")
    for m in METHODS:
        for p in PAIRS:
            wave = candidates[m, p]
            verify(wave, status="ok", target_id=requests[p]["target_id"],
                   speaker_order=requests[p]["speaker_order"], source_seconds=float(prior["utlsa", p]["source_seconds"]))
            check(float(wave["source_seconds"]) > 0 and float(wave["target_seconds"]) > 0, "Audio durations")
        for (target,), row in groups_table.items():
            verify(row, n_per_condition=10, **{m: sum(outcomes[m, p, "large-v3"] for p in PAIRS
                                                     if requests[p]["target_id"] == target)})
        for (relation,), row in durations.items():
            selected = [p for p in PAIRS if (float(candidates[m, p]["target_seconds"]) >
                        float(candidates[m, p]["source_seconds"])) == (relation == "target_longer")]
            check(len(selected) == (20 if relation == "target_longer" else 80), "Duration counts")
            verify(row, n_per_condition=len(selected), **{m: sum(outcomes[m, p, "large-v3"] for p in selected)})
    hypotheses = {"ce_sum": "H1", "full_frame": "H2", "single_proxy_mean": "H3"}
    left = endpoints["utlsa", "large-v3"]
    for (name,), row in pairs.items():
        rights = [endpoints[m, "large-v3"] for m in (SINGLES if name == "single_proxy_mean" else (name,))]
        deltas = [a - mean(b) for a, b in zip(left, zip(*rights))]
        delta = 100 * mean(deltas)
        primary = name in hypotheses
        groups, omissions = [], []
        for target in TARGETS:
            indices = [i for i, p in enumerate(order) if requests[p]["target_id"] == target]
            keep = [i for i in range(100) if i not in indices]
            gap, omitted = 100 * mean(deltas[i] for i in indices), 100 * mean(deltas[i] for i in keep)
            groups.append(dict(target_id=target, n_requests=10, n_unknown_pairs=0,
                               delta_pp=gap, logical_low_pp=gap, logical_high_pp=gap))
            omissions.append(dict(excluded_target=target, n_requests=90, delta_pp=omitted,
                                  logical_low_pp=omitted, logical_high_pp=omitted))
            verify(target_comparisons[name, target], **groups[-1])
            verify(omissions_table[name, target], **omissions[-1])
        verify(row, n_requests=100, primary=primary, hypothesis=hypotheses.get(name),
               endpoint="large-v3", left_method="utlsa", right_method=name,
               right_definition="paired_arithmetic_mean_of_three_independent_single_proxy_conditions"
                                if name == "single_proxy_mean" else "binary_condition",
               **cells(left, rights), delta_pp=delta, logical_low_pp=delta, logical_high_pp=delta,
               interval_status="computed", family_confidence=1 - ALPHA / FAMILY_SIZE if primary else None,
               by_target=groups, leave_one_target_out=omissions, target_unknown=0,
               target_wins=sum(g["delta_pp"] > 0 for g in groups), target_ties=sum(g["delta_pp"] == 0 for g in groups),
               target_losses=sum(g["delta_pp"] < 0 for g in groups),
               leave_one_target_low_pp=min(g["delta_pp"] for g in omissions),
               leave_one_target_high_pp=max(g["delta_pp"] for g in omissions))
        if with_intervals:
            lo, hi, flo, fhi = bootstrap(deltas)
            verify(row, ci95_low_pp=lo, ci95_high_pp=hi,
                   family_ci_low_pp=flo if primary else None, family_ci_high_pp=fhi if primary else None)
        if primary:
            low, high = float(row["family_ci_low_pp"]), float(row["family_ci_high_pp"])
            verify(row, family_margin_10pp_relation="lower_above_10pp" if low > 10 else
                   "upper_below_10pp" if high < 10 else "interval_crosses_10pp")
        else:
            verify(row, family_ci_low_pp=None, family_ci_high_pp=None, family_margin_10pp_relation=None)
    costs = table("job_costs", ("job_number",))
    resources = table("resource_summary", ("split", "phase", "status"))
    totals = {}
    check({int(k[0]) for k in costs} == set(range(1, len(costs) + 1)), "Job numbering")
    for row in costs.values():
        check(int(row["gpu"]) in range(4) and math.isfinite(float(row["wall_s"])) and
              float(row["wall_s"]) >= 0, "Job accounting")
        key = tuple(row[k] for k in ("split", "phase", "status"))
        totals.setdefault(key, []).append(float(row["wall_s"]) / 3600)
    check(totals.keys() == resources.keys(), "Resource summary groups")
    for key, hours in totals.items():
        verify(resources[key], jobs=len(hours), gpu_hours=sum(hours))
    provenance = json.loads((DATA / "provenance.json").read_text(encoding="utf-8"))
    costs_summary = provenance["resources"]
    hours = sum(float(row["wall_s"]) for row in costs.values()) / 3600
    verify(costs_summary, extra_gpu_h=hours, total_gpu_h=costs_summary["prior_gpu_h"] + hours,
           smoke_gpu_h=sum(float(r["wall_s"]) for r in costs.values() if r["split"] == "smoke") / 3600,
           available_h=costs_summary["cap_gpu_h"] - costs_summary["prior_gpu_h"] - hours)
    print("PASS ablation: 600 candidates, 2400 readouts, 2 proxy unknowns, 6 contrasts, 10 targets."
          + (" Verified 6 descriptive and 3 adjusted bootstrap intervals." if with_intervals else
             " Bootstrap intervals skipped (use --bootstrap)."))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bootstrap", action="store_true", help="Also reproduce paired intervals with NumPy.")
    main(parser.parse_args().bootstrap)
