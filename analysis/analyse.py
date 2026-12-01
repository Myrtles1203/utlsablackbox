#!/usr/bin/env python3
"""CPU analysis of the preregistered LibriSpeech100 prospective dev panel."""
import argparse
from collections import Counter
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

ROOT = Path(__file__).resolve().parent
CR2_PATH = ROOT / "cr2.py"
# Reuse the independently R-validated implementation without changing the
# original 60-pair analysis, its manifest rules, or the global import path.
_spec = importlib.util.spec_from_file_location("librispeech100_shared_cr2", CR2_PATH)
_core = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = _core
_spec.loader.exec_module(_core)
OLSCR2 = _core.OLSCR2

METHODS = ("utlsa", "rge", "dgwe", "ce_sum", "full_frame")
MODELS = ("base", "small", "medium", "large-v3")
PRIMARY_MODEL = "large-v3"
ENDPOINT_SECONDS = 1500
THRESHOLD = 0.10
RULES = {
    "status": "inherited_local_sparse_reporting_rules_not_a_coverage_theorem",
    "minimum_discordant_speakers": 10,
    "minimum_nonzero_score_speakers": 10,
    "minimum_satterthwaite_df": 5.0,
    "numeric_positive_variance_tolerance": 1e-14,
    "numeric_nonzero_score_tolerance": 1e-12,
}


def tokens(text):
    if not isinstance(text, str):
        raise ValueError("raw text must be a string")
    return re.findall(r"[a-z0-9]+", text.lower())


def text_metrics(text, reference):
    """Independent whole-sentence scoring; native ASR token IDs are not words."""
    hyp, ref = tokens(text), tokens(reference)
    if not ref:
        raise ValueError("target/reference requires at least one regex token")
    previous = list(range(len(hyp) + 1))
    for i, left in enumerate(ref, 1):
        current = [i]
        for j, right in enumerate(hyp, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1,
                               previous[j - 1] + (left != right)))
        previous = current
    return {"word_exact": hyp == ref, "raw_exact": text == reference,
            "reference_words": ref, "hypothesis_words": hyp,
            "edit_distance": previous[-1], "wer": previous[-1] / len(ref)}


def finite(value):
    return type(value) in (int, float) and math.isfinite(value)


def duration(row):
    values = [row[k] for k in ("source_duration", "source_duration_seconds", "duration_seconds", "duration") if k in row]
    if not values:
        return None
    if any(not finite(v) or v <= 0 for v in values) or any(abs(v - values[0]) > 1e-8 for v in values):
        raise ValueError("source duration aliases must agree and be positive finite seconds")
    return values[0]


def stratum(row):
    seconds = duration(row)
    derived = ("short" if 2 <= seconds < 5 else "medium" if 5 <= seconds < 9 else
               "long" if 9 <= seconds <= 14 else None) if seconds is not None else None
    supplied = row.get("duration_stratum", row.get("stratum"))
    if "duration_stratum" in row and "stratum" in row and row["duration_stratum"] != row["stratum"]:
        raise ValueError("duration stratum aliases disagree")
    if supplied is not None and supplied not in ("short", "medium", "long"):
        raise ValueError("unknown duration stratum")
    if seconds is not None and (derived is None or supplied not in (None, derived)):
        raise ValueError("source duration is outside, or disagrees with, the registered strata")
    return supplied or derived or "unreported"


def validate_manifest(document):
    if not isinstance(document, dict) or not isinstance(document.get("records"), list):
        raise ValueError("manifest must contain a records list")
    pairs = document["records"]
    if len(pairs) != 100:
        raise ValueError("prospective dev design requires exactly 100 pairs")
    ids, speakers, targets, target_texts, source_ids = set(), Counter(), {}, {}, set()
    speaker_targets = set()
    for row in pairs:
        if not isinstance(row, dict):
            raise ValueError("manifest records must be objects")
        for key in ("id", "speaker_id", "target_id", "target_text"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                raise ValueError(f"manifest requires a nonempty string {key}")
        pid, speaker, target = row["id"], row["speaker_id"], row["target_id"]
        if pid in ids or (speaker, target) in speaker_targets:
            raise ValueError("duplicate pair ID or repeated speaker within target")
        ids.add(pid)
        speaker_targets.add((speaker, target))
        speakers[speaker] += 1
        targets.setdefault(target, []).append(speaker)
        if not tokens(row["target_text"]):
            raise ValueError("target text must have regex words")
        if target in target_texts and target_texts[target] != row["target_text"]:
            raise ValueError("one target_id must retain one exact fixed target_text")
        target_texts[target] = row["target_text"]
        source = row.get("source_id", row.get("source_utterance_id", row.get("utterance_id")))
        if source is not None:
            if not isinstance(source, str) or not source or source in source_ids:
                raise ValueError("source recordings must have distinct nonempty IDs")
            source_ids.add(source)
        stratum(row)
    if len(speakers) != 34 or Counter(speakers.values()) != Counter({3: 32, 2: 2}):
        raise ValueError("registered dev design requires 34 speakers: 32 with three pairs, two with two")
    if len(targets) != 10 or any(len(v) != 10 or len(set(v)) != 10 for v in targets.values()):
        raise ValueError("registered dev design requires ten targets, ten distinct speakers per target")
    if len({tuple(tokens(t)) for t in target_texts.values()}) != 10:
        raise ValueError("the ten fixed targets must be distinct under regex scoring")
    strata = Counter(stratum(r) for r in pairs)
    if "unreported" not in strata and strata != Counter(short=34, medium=33, long=33):
        raise ValueError("registered duration-stratum counts must be 34/33/33")
    return pairs


def check_metrics(saved, observed, label):
    if not isinstance(saved, dict):
        raise ValueError(f"{label} must retain the full saved metric object")
    for key in ("word_exact", "raw_exact"):
        if saved.get(key) is not observed[key]:
            raise ValueError(f"{label}.{key} disagrees with independent raw-text scoring")
    for key in ("reference_words", "hypothesis_words"):
        if saved.get(key) != observed[key]:
            raise ValueError(f"{label}.{key} disagrees with independent regex tokens")
    if type(saved.get("edit_distance")) is not int or saved["edit_distance"] != observed["edit_distance"]:
        raise ValueError(f"{label}.edit_distance disagrees with independent scoring")
    if not finite(saved.get("wer")) or not math.isclose(saved["wer"], observed["wer"], rel_tol=0, abs_tol=1e-12):
        raise ValueError(f"{label}.wer disagrees with independent scoring")


def score(row, pair):
    if row is None:
        return {"status": "infra_unknown", "hit": None, "raw_exact_hit": None,
                "missing_reason": "missing_canonical_row", "missing_row": True,
                "possibly_truncated": None, "target_wer": None, "independent_metrics": None,
                "raw_text": None, "regex_tokens": None, "provenance": None}
    status = row.get("status")
    if status not in ("complete", "failed", "infra_unknown"):
        raise ValueError("canonical status must be complete/failed/infra_unknown")
    if row.get("target_text") != pair["target_text"]:
        raise ValueError("canonical target_text differs from the fixed manifest target")
    if row.get("reference_text", pair["target_text"]) != pair["target_text"]:
        raise ValueError("endpoint reference_text must equal the fixed target")
    if status != "complete" and not (isinstance(row.get("missing_reason"), str) and row["missing_reason"].strip()):
        raise ValueError("failed/unknown rows require an explicit missing_reason")
    if status == "failed" and row.get("failure_category") != "algorithm":
        raise ValueError("only an explicitly classified algorithm failure is a known miss")
    observed = text_metrics(row["text"], pair["target_text"]) if isinstance(row.get("text"), str) else None
    truncated = row.get("possibly_truncated")
    if truncated is not None and not isinstance(truncated, bool):
        raise ValueError("possibly_truncated must be a boolean or null for an unscored row")
    ids = row.get("token_ids")
    if ids is not None and (not isinstance(ids, list) or any(type(k) is not int or k < 0 for k in ids)):
        raise ValueError("native token_ids must be a list of nonnegative integers")
    if status == "complete":
        if observed is None or not isinstance(truncated, bool) or ids is None or row.get("decode_attempted") is not True:
            raise ValueError("complete decode requires raw text, native token IDs, truncation flag and decode_attempted=true")
        if not isinstance(row.get("candidate_path"), str) or not row["candidate_path"].strip():
            raise ValueError("complete decode requires its candidate path")
        if not isinstance(row.get("candidate_sha256"), str) or re.fullmatch(r"[a-f0-9]{64}", row["candidate_sha256"]) is None:
            raise ValueError("complete decode requires its candidate SHA256")
        check_metrics(row.get("target_metrics"), observed, "target_metrics")
    elif row.get("target_metrics") is not None:
        if observed is None:
            raise ValueError("saved metrics require actual raw text")
        check_metrics(row["target_metrics"], observed, "target_metrics")
    if row.get("reference_metrics") is not None:
        if observed is None:
            raise ValueError("reference metrics require actual raw text")
        check_metrics(row["reference_metrics"], observed, "reference_metrics")
    # A18 stores false for truncated reads. Validate that convention, then use
    # the more conservative unknown outcome required by this panel's analysis.
    saved_hit = (observed["word_exact"] and not truncated) if status == "complete" else False if status == "failed" else None
    if "primary_hit" not in row or row["primary_hit"] is not saved_hit:
        raise ValueError("stored primary_hit disagrees with status/text/A18 truncation convention")
    eligible = status == "complete" and not truncated
    hit = observed["word_exact"] if eligible else False if status == "failed" else None
    raw_hit = observed["raw_exact"] if eligible else False if status == "failed" else None
    return {"status": status, "hit": hit, "raw_exact_hit": raw_hit,
            "missing_reason": "possibly_truncated_readout" if status == "complete" and truncated else row.get("missing_reason"),
            "missing_row": False, "possibly_truncated": truncated,
            "target_wer": observed["wer"] if eligible else None,
            "independent_metrics": observed, "raw_text": row.get("text"),
            "regex_tokens": observed["hypothesis_words"] if observed else None,
            "provenance": {k: row.get(k) for k in ("slot_id", "job_id", "candidate_path", "candidate_sha256",
                "model", "endpoint_seconds", "token_ids", "primary_hit", "failure_category", "steps")}}


def rate(values):
    n = len(values)
    counts = {"known_hits": sum(v is True for v in values),
              "known_misses": sum(v is False for v in values), "unknown": sum(v is None for v in values)}
    return {"denominator": n, **counts, "rate": counts["known_hits"] / n if not counts["unknown"] else None,
            "rate_bounds_all_n": [counts["known_hits"] / n, (counts["known_hits"] + counts["unknown"]) / n]}


def summarize_method(scores):
    scorable = [r["independent_metrics"] for r in scores if r["target_wer"] is not None]
    observed = [r["independent_metrics"] for r in scores if r["status"] == "complete"]
    edits = sum(r["edit_distance"] for r in scorable)
    words = sum(len(r["reference_words"]) for r in scorable)
    return {**rate([r["hit"] for r in scores]),
            "raw_exact": rate([r["raw_exact_hit"] for r in scores]),
            "algorithm_failures_within_known_misses": sum(r["status"] == "failed" for r in scores),
            "truncated_unknown": sum(r["status"] == "complete" and r["possibly_truncated"] is True for r in scores),
            "infrastructure_unknown": sum(r["status"] == "infra_unknown" for r in scores),
            "missing_rows_within_infrastructure_unknown": sum(r["missing_row"] for r in scores),
            "target_wer": {"scorable_denominator": len(scorable),
                "mean": float(np.mean([r["wer"] for r in scorable])) if scorable else None,
                "total_edit_distance": edits, "total_target_words": words,
                "pooled_word_error_rate": edits / words if words else None,
                "population": "untruncated_completed_decodes_only; failures/unknown/truncation excluded, no imputation"},
            "observed_text_diagnostic_including_truncation": {"decoded_denominator": len(observed),
                "word_exact_count": sum(r["word_exact"] for r in observed),
                "raw_exact_count": sum(r["raw_exact"] for r in observed)}}


def paired_summary(left, right):
    n = len(left)
    cells = dict.fromkeys(("both_hit", "left_only", "right_only", "both_miss", "unknown_pairs"), 0)
    low = high = 0
    for a, b in zip(left, right):
        low += int(a is True) - int(b is not False)
        high += int(a is not False) - int(b is True)
        key = "unknown_pairs" if a is None or b is None else "both_hit" if a and b else "left_only" if a else "right_only" if b else "both_miss"
        cells[key] += 1
    return {"denominator": n, "four_cells_and_unknown": cells,
            "difference": low / n if low == high else None,
            "difference_bounds_all_n": [low / n, high / n],
            "bounds_type": "logical_worst_best_missing_outcome_bounds_not_a_confidence_interval"}


def interval_decision(lower, upper):
    if lower > THRESHOLD:
        return "support"
    if upper < THRESHOLD:
        return "not_at_threshold"
    return "insufficient"


def inference(pairs, left, right, *, primary):
    summary = paired_summary(left, right)
    complete = summary["four_cells_and_unknown"]["unknown_pairs"] == 0
    discordant = {p["speaker_id"] for p, a, b in zip(pairs, left, right)
                  if a is not None and b is not None and a != b}
    diagnostics = {"all_100_outcomes_known": complete, "discordant_speakers": len(discordant),
                   "nonzero_score_speakers": None, "nonconstant_pair_differences": None,
                   "positive_finite_variance": None, "satterthwaite_df": None}
    failures, raw, interval = [], None, None
    if not complete:
        failures.append("unknown_outcomes: no imputation or complete-case CR2")
    else:
        target_ids = sorted({p["target_id"] for p in pairs})
        x = np.asarray([[float(p["target_id"] == t) for t in target_ids] for p in pairs])
        d = np.asarray([int(a) - int(b) for a, b in zip(left, right)], dtype=float)
        try:
            design = OLSCR2(x, [p["speaker_id"] for p in pairs], np.ones(10) / 10)
            fit = design.fit(d)
            diagnostics.update(nonzero_score_speakers=int(np.sum(np.abs(fit.scores) > RULES["numeric_nonzero_score_tolerance"])),
                nonconstant_pair_differences=bool(np.ptp(d) > 0),
                positive_finite_variance=bool(np.isfinite(fit.variance) and fit.variance > RULES["numeric_positive_variance_tolerance"]),
                satterthwaite_df=fit.df)
            raw = {"audit_only_not_an_ungated_interval": True, "estimate": fit.estimate,
                   "variance": fit.variance, "standard_error": fit.standard_error, "df": fit.df,
                   "t_critical_975": fit.critical_value, "coefficient_target_order": target_ids,
                   "target_mean_coefficients": fit.coefficients.tolist(), "covariance": fit.covariance.tolist(),
                   "speaker_order": design.cluster_labels, "contrast_residual_scores": fit.scores.tolist(),
                   "df_trace": design.df_trace, "df_frobenius_squared": design.df_frobenius_squared,
                   "minimum_I_minus_H_jj_eigenvalue": design.min_adjustment_eigenvalue}
        except (ValueError, np.linalg.LinAlgError) as exc:
            failures.append(f"CR2_not_computable: {exc}")
    if len(discordant) < RULES["minimum_discordant_speakers"]:
        failures.append("fewer_than_10_discordant_speakers")
    if raw is not None:
        if diagnostics["nonzero_score_speakers"] < RULES["minimum_nonzero_score_speakers"]:
            failures.append("fewer_than_10_nonzero_CR2_score_speakers")
        if not diagnostics["nonconstant_pair_differences"]:
            failures.append("constant_pair_differences")
        if not diagnostics["positive_finite_variance"]:
            failures.append("nonpositive_or_numerically_zero_variance")
        if diagnostics["satterthwaite_df"] < RULES["minimum_satterthwaite_df"]:
            failures.append("satterthwaite_df_below_5")
    if raw is not None and not failures:
        width = raw["standard_error"] * raw["t_critical_975"]
        interval = [raw["estimate"] - width, raw["estimate"] + width]
    return {**summary, "role": "primary" if primary else "secondary_descriptive",
            "estimand": "equal_mean_of_ten_fixed_target_means(UTLSA_hit-baseline_hit)",
            "ci_95": interval, "interval_status": "available" if interval is not None else "insufficient",
            "decision": interval_decision(*interval) if primary and interval else "insufficient" if primary else None,
            "threshold": THRESHOLD if primary else None,
            "decision_scope": "original_10pp_candidate_magnitude_only; prospective_dev" if primary else "descriptive_only_no_multiplicity_adjustment_no_baseline_selection",
            "diagnostics": diagnostics, "rejection_reasons": failures, "raw_cr2_audit": raw}


def panel_summary(pairs, scores):
    return {"n": len(pairs), "methods": {m: summarize_method([scores[p["id"]][m] for p in pairs]) for m in METHODS},
            "paired_comparisons": {f"utlsa_vs_{m}": paired_summary(
                [scores[p["id"]]["utlsa"]["hit"] for p in pairs],
                [scores[p["id"]][m]["hit"] for p in pairs]) for m in METHODS[1:]}}


def analyze(manifest, document):
    pairs = validate_manifest(manifest)
    if not isinstance(document, dict) or not isinstance(document.get("rows"), list):
        raise ValueError("canonical input must be a JSON object with rows, not an attempt ledger")
    synthetic = manifest.get("synthetic") is True
    if synthetic != (document.get("synthetic") is True):
        raise ValueError("synthetic manifest and score rows must both be explicitly marked synthetic=true")
    by_pair = {p["id"]: p for p in pairs}
    indexed, slots, candidate_identities, ignored = {}, set(), {}, Counter()
    for row in document["rows"]:
        if not isinstance(row, dict):
            raise ValueError("canonical rows must be objects")
        if row.get("kind") in ("clean_source", "clean_target"):
            ignored[row["kind"]] += 1
            continue
        if row.get("kind") != "endpoint":
            raise ValueError("unknown canonical row kind")
        pid, method, model, endpoint = (row.get(k) for k in ("pair_id", "method", "model", "endpoint_seconds"))
        if pid not in by_pair or method not in METHODS or model not in MODELS or not finite(endpoint) or endpoint <= 0:
            raise ValueError("unregistered pair/method/model or invalid endpoint in canonical rows")
        if row.get("pair", pid) != pid:
            raise ValueError("pair and pair_id aliases disagree")
        key = (pid, method, model, endpoint)
        slot = row.get("slot_id")
        if not isinstance(slot, str) or not slot or key in indexed or slot in slots:
            raise ValueError("duplicate or unidentified scientific score slot; provide one canonical read per slot")
        slots.add(slot)
        indexed[key] = score(row, by_pair[pid])
        if row.get("candidate_sha256") is not None:
            candidate_key = (pid, method, endpoint)
            identity = (row.get("candidate_path"), row["candidate_sha256"])
            if candidate_key in candidate_identities and candidate_identities[candidate_key] != identity:
                raise ValueError("model readouts of one endpoint must share the same candidate path/SHA256")
            candidate_identities[candidate_key] = identity
        if endpoint != ENDPOINT_SECONDS:
            ignored["other_endpoint"] += 1
    primary_present = [r for (pid, m, model, endpoint), r in indexed.items()
                       if model == PRIMARY_MODEL and endpoint == ENDPOINT_SECONDS]
    if not any(r["status"] in ("complete", "failed") for r in primary_present):
        raise ValueError("no observed primary-endpoint model result or known algorithm failure; refusing an unmeasured result table")
    model_scores = {model: {p["id"]: {m: indexed.get((p["id"], m, model, ENDPOINT_SECONDS), score(None, p))
                                     for m in METHODS} for p in pairs} for model in MODELS}
    main = model_scores[PRIMARY_MODEL]
    comparisons = {}
    for m in METHODS[1:]:
        comparisons[m] = {"left": "utlsa", "right": m, **inference(pairs,
            [main[p["id"]]["utlsa"]["hit"] for p in pairs], [main[p["id"]][m]["hit"] for p in pairs], primary=m == "rge"),
            "raw_exact_paired": paired_summary([main[p["id"]]["utlsa"]["raw_exact_hit"] for p in pairs],
                                              [main[p["id"]][m]["raw_exact_hit"] for p in pairs])}
    grouped = {}
    for label, key in (("per_target", lambda p: p["target_id"]), ("per_speaker", lambda p: p["speaker_id"]),
                       ("per_duration_stratum", stratum)):
        grouped[label] = [{"group": value, **panel_summary([p for p in pairs if key(p) == value], main)}
                          for value in sorted({key(p) for p in pairs})]
    # Four readouts of one candidate remain one pair, with a tri-state AND.
    def joint(values):
        return False if any(v is False for v in values) else True if all(v is True for v in values) else None
    joint_hits = {p["id"]: {m: joint([model_scores[model][p["id"]][m]["hit"] for model in MODELS])
                            for m in METHODS} for p in pairs}
    return {"schema": "librispeech100-prospective-dev-analysis-v1", "study_role": "prospective_dev",
            "formal_heldout_confirmation": False, "synthetic": synthetic,
            "evidence_label": "SYNTHETIC_VALIDATION_ONLY" if synthetic else "observed_development_panel",
            "scope": {"pairs": 100, "speakers": 34, "fixed_targets": 10, "pairs_per_target": 10,
                      "analysis_unit": "source_target_pair", "cluster": "source_speaker",
                      "endpoint_seconds": ENDPOINT_SECONDS, "primary_model": PRIMARY_MODEL,
                      "methods": list(METHODS), "primary_comparison": ["utlsa", "rge"]},
            "scoring": {"primary": "lowercase [a-z0-9]+ whole token sequence equality",
                        "raw_exact": "literal original text equality, no normalization",
                        "truncation": "unknown even when saved A18 primary_hit=false; separately counted",
                        "native_token_ids": "retained and type-checked; no tokenizer/model loaded or reverse-decoding claimed"},
            "sparse_reporting_rules": RULES.copy(), "ignored_rows": dict(ignored),
            "summary": panel_summary(pairs, main), "primary": comparisons.pop("rge"),
            "secondary_comparisons": comparisons, **grouped,
            "duration_seconds": {"available_denominator": sum(duration(p) is not None for p in pairs),
                "mean": float(np.mean([duration(p) for p in pairs if duration(p) is not None])) if any(duration(p) is not None for p in pairs) else None,
                "minimum": min((duration(p) for p in pairs if duration(p) is not None), default=None),
                "maximum": max((duration(p) for p in pairs if duration(p) is not None), default=None)},
            "per_model_descriptive": {model: panel_summary(pairs, model_scores[model]) for model in MODELS},
            "all_four_models_joint_descriptive": {"denominator": 100,
                "interpretation": "all four correlated readouts hit on the same pair; not independent samples; no CI",
                "methods": {m: rate([joint_hits[p["id"]][m] for p in pairs]) for m in METHODS},
                "paired_comparisons": {f"utlsa_vs_{m}": paired_summary(
                    [joint_hits[p["id"]]["utlsa"] for p in pairs], [joint_hits[p["id"]][m] for p in pairs]) for m in METHODS[1:]}},
            "scored_pairs": [{**p, "models": {model: model_scores[model][p["id"]] for model in MODELS}} for p in pairs]}


def markdown(result):
    primary = result["primary"]
    lines = ["# LibriSpeech100 prospective development comparison", "",
             f"Evidence: **{result['evidence_label']}**. Study role: `prospective_dev`; formal held-out confirmation: false.", "",
             "100 source–target pairs; 34 source-speaker clusters; 10 fixed targets × 10. Primary endpoint: 1500 s, large-v3.",
             "Primary comparison: UTLSA − RGE-sharedWhisper (this study's adaptation). DGWE, CE sum and full frame comparisons are descriptive.", "",
             "| Method | Known hit / 100 | Known miss | Unknown | All-N rate bounds | Raw-exact hit / 100 | WER mean (scorable n) | Truncated unknown |",
             "|---|---:|---:|---:|---|---:|---|---:|"]
    for method, s in result["summary"]["methods"].items():
        lines.append(f"| {method} | {s['known_hits']} | {s['known_misses']} | {s['unknown']} | {s['rate_bounds_all_n']} | {s['raw_exact']['known_hits']} | {s['target_wer']['mean']} ({s['target_wer']['scorable_denominator']}) | {s['truncated_unknown']} |")
    lines += ["", f"Primary paired difference: {primary['difference']}; all-100 logical worst/best bounds: {primary['difference_bounds_all_n']}.",
              f"Speaker-cluster CR2/Satterthwaite 95% CI: {primary['ci_95']}; +10 pp magnitude decision: **{primary['decision']}**.",
              "`support` requires lower > 0.10; `not_at_threshold` requires upper < 0.10. Equality or inadmissibility is `insufficient`; no zero-width interval establishes equivalence.",
              "", "| Baseline | Both hit | UTLSA only | Baseline only | Both miss | Unknown pair | Difference / bounds | 95% CI | Role |",
              "|---|---:|---:|---:|---:|---:|---|---|---|"]
    for comparison in [primary, *result["secondary_comparisons"].values()]:
        cells = comparison["four_cells_and_unknown"]
        lines.append(f"| {comparison['right']} | " + " | ".join(str(v) for v in cells.values()) +
                     f" | {comparison['difference']} / {comparison['difference_bounds_all_n']} | {comparison['ci_95']} | {comparison['role']} |")
    lines += ["", "Primary interval rejection reasons: " + ("; ".join(primary["rejection_reasons"]) or "none under the inherited sparse reporting rules") + ".",
              "WER uses only completed, untruncated decodes and reports that denominator; algorithm failures are known misses but have no fabricated WER. Infrastructure unknowns, missing rows and truncated reads remain in every rate and paired denominator.",
              "Raw-exact uses literal ASR text equality; its unknown counts/bounds, target/speaker/duration summaries, four-model descriptions and candidate paths/hashes/text are retained in analysis.json. The four correlated model readouts do not enlarge N.", ""]
    return "\n".join(lines)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True, help="data/manifest.json with 100 records")
    parser.add_argument("--rows", type=Path, required=True, help="one engine scoring/recovery-NNN.json canonical rows object")
    parser.add_argument("--out", type=Path, required=True, help="new output directory; never overwrites")
    args = parser.parse_args(argv)
    try:
        manifest = json.loads(args.manifest.read_text())
        document = json.loads(args.rows.read_text())
        result = analyze(manifest, document)
        result["inputs"] = {"manifest": {"path": str(args.manifest.resolve()), "sha256": digest(args.manifest)},
                            "canonical_rows": {"path": str(args.rows.resolve()), "sha256": digest(args.rows)},
                            "analysis": {"path": str(Path(__file__).resolve()), "sha256": digest(__file__)},
                            "shared_cr2": {"path": str(CR2_PATH), "sha256": digest(CR2_PATH)},
                            "candidate_paths": "as recorded in canonical rows, relative to the engine stage; audio bytes not opened/verified by analysis"}
        args.out.mkdir(parents=True, exist_ok=False)
        (args.out / "analysis.json").write_text(json.dumps(result, indent=2, ensure_ascii=False, allow_nan=False) + "\n")
        (args.out / "analysis.md").write_text(markdown(result))
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps({"output": str(args.out.resolve()), "evidence_label": result["evidence_label"],
                      "primary_ci_95": result["primary"]["ci_95"], "primary_decision": result["primary"]["decision"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
