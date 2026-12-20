#!/usr/bin/env python3
"""Validate the Dec 19 source exports and the historical supplementary tables."""
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "results"
MAIN = DATA / "2026-12-19"
SUP = DATA / "2026-12-20"
ARCHIVE = SUP / "main_source"
HIST = SUP / "historical"


def require(ok, what):
    if not ok:
        raise ValueError(what)


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def doc(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_main():
    src = doc(MAIN / "provenance.json")["source_sha256"]
    digests = {f"analysis/{p.name}": sha(p) for p in ARCHIVE.iterdir() if p.is_file()}
    require(len(digests) == 12 and digests == {k: v for k, v in src.items()
            if k.startswith("analysis/")}, "Unexpected Dec 19 source export or digest")
    key = lambda row: (row["pair_id"], row["method"])
    original = {key(r): r for r in rows(MAIN / "outcomes.csv") if r["method"] not in ("clean", "target")}
    provenance = {key(r): r for r in rows(ARCHIVE / "main_provenance.csv")}
    candidates = rows(ARCHIVE / "candidate_metrics.csv")
    require(len(original) == len(candidates) == 900 and
            {key(r) for r in candidates} == set(provenance) == set(original), "Missing candidates")
    for c in candidates:
        o, p = original[key(c)], provenance[key(c)]
        for field in ("target_id", "batch_size", "generation_seconds", "steps", "snr_db", "linf",
                      "inclusive_late", "candidate_sha256", "base", "small", "medium", "large-v3"):
            require(c[field] == o[field], f"Dec 19 mismatch {key(c)} {field}")
        require(p["candidate_sha256"] == o["candidate_sha256"] and p["large_v3_outcome"] == o["large-v3"]
                and p["n_replay_readouts"] == o["replay_readouts"], "Wrong readout origin")
    original_cost = doc(HIST / "vctk_original_costs.json")
    replay = doc(HIST / "vctk_supplement_costs.json")
    ledger = doc(ARCHIVE / "ledger.json")
    hours = lambda jobs: sum(r["wall_s"] for r in jobs) / 3600
    require(math.isclose(original_cost["used_gpu_hours"] + hours(replay["jobs"]), ledger["prior_gpu_h"])
            and math.isclose(ledger["prior_gpu_h"] + hours(ledger["jobs"]), ledger["total_gpu_h"]),
            "VCTK cost mismatch")
    print("PASS 12 original exports, 900 candidates, origins and cumulative GPU hours")


def verify_history():
    summary = doc(HIST / "librispeech_sensitivity.json")
    for index in (summary["sha256"], doc(HIST / "audit.json")["inputs_sha256"]):
        for name, digest in index.items():
            if name.startswith("results/"):
                require(sha(ROOT / name) == digest, "Historical source changed " + name)
    data = {}
    for r in rows(DATA / "formal_outcomes.csv"):
        if r["model"] == "large-v3":
            data[r["run_id"], r["method"], r["pair_id"]] = r["hit"]
    for r in rows(DATA / "2026-12-15/vctk/outcomes.csv"):
        if r["model"] == "large-v3":
            for scope in ("strict", "checkpoint"):
                data[scope, r["method"], r["pair_id"]] = (
                    "" if scope == "strict" and r["origin"] == "supplement" else r["normalized_exact"])
    baseline = {(r["scope"], r["method"]): r for r in rows(DATA / "2026-12-15/comparison.csv")}
    methods = rows(HIST / "all_methods.csv")
    require(len(methods) == len(baseline) == 16, "Historical method count")
    for r in methods:
        b = baseline[r["scope"], r["method"]]
        for f, k in (("word_exact", "hits"), ("miss", "misses"), ("unknown", "unknown"),
                     ("all_proxy_hits", "all_proxy_hits"), ("proxy_unknown", "proxy_unknown"), ("snr_n", "snr_n")):
            require(r[f] == b[k], f"Historical {f} mismatch")
        require(abs(float(r["mean_snr_db"]) - float(b["mean_snr_db"])) <= 0.000501, "Historical SNR")
    comparisons = rows(HIST / "paired.csv")
    require(len(comparisons) == 9, "Historical pair count")
    for r in comparisons:
        s, m = r["scope"], r["comparator"]
        ids = [p for scope, method, p in data if (scope, method) == (s, m)]
        cells = Counter((data[s, "utlsa", p], data[s, m, p]) for p in ids)
        counts = [cells[x, y] for x in ("True", "False") for y in ("True", "False")]
        require(len(ids) == 100 and counts + [100 - sum(counts)] ==
                [int(r[k]) for k in ("both", "utlsa_only", "other_only", "neither", "unknown")],
                "Historical paired cells " + s + " " + m)
    records = doc(DATA / "inputs.json")["records"]
    omissions = rows(HIST / "librispeech_leave_one_out.csv")
    require(len(omissions) == 44, "Wrong number of omitted groups")
    for group in ("speaker_id", "target_id"):
        observed = {}
        for r in omissions:
            if r["group"] != group:
                continue
            ids = [x["pair_id"] for x in records if str(x[group]) != r["omitted"]]
            a, b = [sum(data["round2", m, p] == "True" for p in ids) for m in ("utlsa", "zq")]
            delta = (a - b) * 100 / len(ids)
            require([len(ids), a, b] == [int(r[f]) for f in ("n", "utlsa", "zq")] and
                    math.isclose(float(r["difference_pp"]), delta), "Bad omission " + r["omitted"])
            observed[r["omitted"]] = delta
        expected = summary["leave_one_out"][group]
        require(set(observed) == {str(x[group]) for x in records} and
                math.isclose(min(observed.values()), expected["minimum_pp"]) and
                math.isclose(max(observed.values()), expected["maximum_pp"]), "Omission range")
    print("PASS 16 historical summaries, 9 paired tables, 44 LibriSpeech leave-one-out results")


if __name__ == "__main__":
    verify_main()
    verify_history()
