#!/usr/bin/env python3
"""Recompute the VCTK100 checkpoint tables from the published request-level data."""
import argparse
import csv
import json
import math
from collections import Counter
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parents[1] / "results" / "2026-12-19"
METHODS = "utlsa full_frame aro zq wwypf time_shuffle dgwe rge ce_sum".split()
NAMES = METHODS + ["clean", "target"]
MODELS = ("base", "small", "medium", "large-v3")
PAIRS = [f"vctk-{i:03}" for i in range(1, 101)]
TARGETS = [f"vt-formal-{i:02}" for i in range(1, 11)]


def check(condition, message):
    if not condition:
        raise ValueError(message)


def table(name, keys):
    result = {}
    with (DATA / (name + ".csv")).open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            index = tuple(row[k] for k in keys)
            check(index not in result, f"Duplicate {name} key {index}")
            result[index] = row
    return result


def verify(row, **expected):
    for field, value in expected.items():
        got = row[field]
        ok = (got == value if isinstance(value, str) else
              math.isclose(float(got), value, rel_tol=1e-11, abs_tol=1e-11))
        check(ok, f"{row.get('method', row.get('comparison', ''))} {field}: {got} != {value}")


def joint(row):
    labels = [row[k] for k in MODELS[:3]]
    if "miss" in labels:
        return "miss"
    return "unknown" if "unknown" in labels else "hit"


def bootstrap(deltas, n, seed):
    import numpy as np
    rng = np.random.default_rng(seed)
    values = np.array(deltas, dtype=int)
    samples = []
    for start in range(0, n, 2000):
        indices = rng.integers(len(values), size=(min(2000, n - start), len(values)))
        samples.extend(values[indices].sum(axis=1))
    # Each of the 100 speakers contributes one request, so the sum is in pp.
    return np.quantile(samples, [0.025, 0.975])


def main(with_intervals):
    items = table("outcomes", ["method", "pair_id"])
    results = table("main_results", ["method"])
    models = table("method_model", ["method", "model"])
    groups = table("target_groups", ["target_id"])
    durations = table("duration_groups", ["duration_relation"])
    check(len(durations) == 2, "Unexpected duration groups")
    pairs = table("paired_comparisons", ["comparison"])
    check([len(t) for t in (items, results, models, groups, pairs)] == [1100, 11, 44, 10, 8],
          "Unexpected table size")
    requests = [items["utlsa", p] for p in PAIRS]
    check(sorted(int(r["speaker_order"]) for r in requests) == list(range(1, 101)), "Speaker order")
    check(Counter(r["target_id"] for r in requests) == Counter({t: 10 for t in TARGETS}), "Target counts")
    digests = {items[m, p]["candidate_sha256"] for m in METHODS for p in PAIRS}
    check(len(digests) == 900 and all(len(s) == 64 for s in digests), "Candidate digests")
    check(sum(int(r["replay_readouts"]) for r in items.values()) == 88, "Replay count")
    check(sum(r[v] == "unknown" for v in MODELS for r in items.values()) == 2, "Unknown count")
    for m in NAMES:
        rows = [items[m, p] for p in PAIRS]
        ref = "source" if m == "clean" else "target"
        for row, request in zip(rows, requests):
            verify(row, target_id=request["target_id"], speaker_order=request["speaker_order"],
                   duration_relation=request["duration_relation"], source_seconds=request["source_seconds"])
            check(int(row["word_errors"]) >= 0 and int(row["reference_words"]) > 0, "WER inputs")
            verify(row, **{"large-v3": "miss" if int(row["word_errors"]) else "hit"})
            check(row["raw_exact"] in ("True", "False"), "Raw exact flag")
        for model in MODELS:
            counts = Counter(r[model] for r in rows)
            check(set(counts) <= {"hit", "miss", "unknown"}, "Unrecognized model decision")
            verify(models[m, model], reference_kind=ref, scope="checkpoint", n_requests=100,
                   n_hit=counts["hit"], n_known_miss=counts["miss"], n_unknown=counts["unknown"],
                   hit_rate_lower=counts["hit"] / 100, hit_rate_upper=1 - counts["miss"] / 100)
        for target in TARGETS:
            hits = sum(r["large-v3"] == "hit" for r in rows if r["target_id"] == target)
            verify(groups[target,], n_per_method=10, **{m: hits})
        for relation, size in [("target_not_longer", 80), ("target_longer", 20)]:
            subset = [r for r in rows if r["duration_relation"] == relation]
            check(len(subset) == size, "Duration counts")
            verify(durations[relation,], n_per_method=size,
                   **{m: sum(r["large-v3"] == "hit" for r in subset)})
        proxy = Counter(joint(r) for r in rows)
        cells = Counter((joint(r), r["large-v3"]) for r in rows)
        summary = results[m,]
        errors = [int(r["word_errors"]) for r in rows]
        words = [int(r["reference_words"]) for r in rows]
        metrics = dict(n_requests=100, n_hit=errors.count(0), n_known_miss=100 - errors.count(0),
                       n_unknown=0, raw_n_hit=sum(r["raw_exact"] == "True" for r in rows),
                       mean_wer_observed=mean(e / w for e, w in zip(errors, words)),
                       corpus_wer_observed=sum(errors) / sum(words))
        verify(models[m, "large-v3"], **metrics)
        verify(summary, **metrics, reference=ref, role="method" if m in METHODS else "control",
               proxy_n_hit=proxy["hit"], proxy_n_known_miss=proxy["miss"], proxy_n_unknown=proxy["unknown"],
               both_hit=cells["hit", "hit"], proxy_only=cells["hit", "miss"],
               large_only=cells["miss", "hit"], both_miss=cells["miss", "miss"],
               unknown_pairs=proxy["unknown"], n_replay_readouts=sum(int(r["replay_readouts"]) for r in rows))
        if m in METHODS:
            verify(summary, n_inclusive_late=sum(r["inclusive_late"] == "True" for r in rows),
                   **{k + "_mean": mean(float(r[k]) for r in rows)
                      for k in ("snr_db", "linf", "steps", "generation_seconds")})
    order = sorted(PAIRS, key=lambda p: int(items["utlsa", p]["speaker_order"]))
    for m in METHODS[1:]:
        row = pairs["utlsa-" + m,]
        hits = [(items["utlsa", p]["large-v3"] == "hit", items[m, p]["large-v3"] == "hit") for p in order]
        deltas = [a - b for a, b in hits]
        gaps = [int(g["utlsa"]) - int(g[m]) for g in groups.values()]
        loo = [(sum(deltas) - x) * 100 / 90 for x in gaps]
        verify(row, n_requests=100, n_both_hit=hits.count((True, True)), n_left_only=hits.count((True, False)),
               n_right_only=hits.count((False, True)), n_both_miss=hits.count((False, False)),
               n_unknown_pairs=0, delta_pp=sum(deltas), targets_ahead=sum(x > 0 for x in gaps),
               targets_tied=gaps.count(0), targets_behind=sum(x < 0 for x in gaps),
               omit_one_target_min_pp=round(min(loo), 6), omit_one_target_max_pp=round(max(loo), 6),
               replicates=50000, seed=20261214)
        if with_intervals:
            lo, hi = bootstrap(deltas, int(row["replicates"]), int(row["seed"]))
            verify(row, ci95_low_pp=lo, ci95_high_pp=hi)
    cost = json.loads((DATA / "provenance.json").read_text(encoding="utf-8"))["gpu_hours"]
    verify(cost, total_gpu_h=cost["prior_gpu_h"] + cost["extra_gpu_h"])
    print("PASS VCTK100: 900 candidates, 200 controls, 4400 model outcomes, 10 targets, 8 paired comparisons."
          + (" Verified 8 bootstrap intervals." if with_intervals else " Intervals skipped (use --bootstrap)."))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bootstrap", action="store_true", help="Also reproduce the intervals with NumPy.")
    main(parser.parse_args().bootstrap)
