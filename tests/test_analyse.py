"""Synthetic-only CPU tests. These fixtures are not measured model results."""
from collections import Counter
from copy import deepcopy
import csv
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "analysis"))
import analyse as a


def synthetic_manifest():
    """Synthetic IDs and sentences; registered 34-speaker/10-target structure."""
    slots = [(j, k, (j + offset) % 10) for j in range(34)
             for k, offset in enumerate((0, 3, 6)) if (j, k) not in ((0, 1), (10, 2))]
    slots.sort(key=lambda item: (item[2], item[0], item[1]))
    return {"synthetic": True, "records": [
        {"id": f"SYNTHETIC-pair-{i:03}", "speaker_id": f"SYNTHETIC-speaker-{j:02}",
         "source_utterance_id": f"SYNTHETIC-source-{j:02}-{k}",
         "target_id": f"SYNTHETIC-target-{t:02}", "target_text": f"Synthetic target sentence {t}.",
         "duration": (3., 7., 11.)[k], "stratum": ("short", "medium", "long")[k]}
        for i, (j, k, t) in enumerate(slots)]}


def synthetic_rows(manifest, hits=None, models=(a.PRIMARY_MODEL,)):
    if hits is None:
        hits = {m: [bool((i * 7 + j * 3) % 17 < 7) for i in range(100)] for j, m in enumerate(a.METHODS)}
    rows = []
    for i, pair in enumerate(manifest["records"]):
        for method in a.METHODS:
            # Mock paths and hashes are explicitly synthetic; no audio is made.
            text = pair["target_text"] if hits[method][i] else "Synthetic different words."
            for model in models:
                rows.append({"kind": "endpoint", "pair_id": pair["id"], "pair": pair["id"],
                    "method": method, "model": model, "endpoint_seconds": 1500.,
                    "slot_id": f"{pair['id']}--{method}--1500--{model}", "job_id": "SYNTHETIC-score",
                    "target_text": pair["target_text"], "reference_text": pair["target_text"],
                    "status": "complete", "text": text, "token_ids": [1, 2],
                    "possibly_truncated": False, "primary_hit": hits[method][i], "decode_attempted": True,
                    "candidate_path": f"SYNTHETIC_ONLY/{pair['id']}/{method}.wav", "candidate_sha256": "a" * 64,
                    "target_metrics": a.text_metrics(text, pair["target_text"]),
                    "reference_metrics": a.text_metrics(text, pair["target_text"]),
                    "failure_category": None, "missing_reason": None})
    return {"synthetic": True, "rows": rows}


def find(document, pair_index, method="utlsa", model=a.PRIMARY_MODEL):
    return next(r for r in document["rows"] if r["pair_id"] == f"SYNTHETIC-pair-{pair_index:03}"
                and r["method"] == method and r["model"] == model)


def unknown(row):
    row.update(status="infra_unknown", text=None, token_ids=None, primary_hit=None,
               target_metrics=None, reference_metrics=None, decode_attempted=False,
               failure_category="infrastructure", missing_reason="SYNTHETIC_external_interruption")


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.manifest = synthetic_manifest()

    def test_balanced_100_repeated_speakers_and_four_models_keep_n_100(self):
        pairs = a.validate_manifest(self.manifest)
        self.assertEqual(Counter(Counter(p["speaker_id"] for p in pairs).values()), {3: 32, 2: 2})
        self.assertTrue(all(v == 10 for v in Counter(p["target_id"] for p in pairs).values()))
        result = a.analyze(self.manifest, synthetic_rows(self.manifest, models=a.MODELS))
        self.assertTrue(result["synthetic"])
        self.assertEqual(result["evidence_label"], "SYNTHETIC_VALIDATION_ONLY")
        self.assertEqual(result["study_role"], "prospective_dev")
        self.assertFalse(result["formal_heldout_confirmation"])
        self.assertEqual(result["summary"]["n"], 100)
        self.assertEqual(result["all_four_models_joint_descriptive"]["denominator"], 100)
        self.assertTrue(all(v["n"] == 100 for v in result["per_model_descriptive"].values()))
        self.assertEqual([x["n"] for x in result["per_duration_stratum"]], [33, 33, 34])
        self.assertEqual(len(result["per_speaker"]), 34)
        self.assertEqual(len(result["per_target"]), 10)
        self.assertEqual(len(result["scored_pairs"]), 100)

    def hand_cells(self):
        hits = {m: [False] * 100 for m in a.METHODS}
        hits["utlsa"] = [True] * 50 + [False] * 50
        hits["rge"] = [True] * 20 + [False] * 30 + [True] * 10 + [False] * 40
        return synthetic_rows(self.manifest, hits)

    def test_known_four_cells_and_paired_difference_hand_calculation(self):
        result = a.analyze(self.manifest, self.hand_cells())
        p = result["primary"]
        self.assertEqual(p["four_cells_and_unknown"], {"both_hit": 20, "left_only": 30,
            "right_only": 10, "both_miss": 40, "unknown_pairs": 0})
        self.assertAlmostEqual(p["difference"], .20)
        self.assertEqual(p["difference_bounds_all_n"], [.20, .20])
        self.assertEqual(result["summary"]["methods"]["utlsa"]["known_hits"], 50)
        self.assertEqual(result["summary"]["methods"]["rge"]["rate"], .30)
        self.assertEqual(p["raw_exact_paired"]["four_cells_and_unknown"], p["four_cells_and_unknown"])
        self.assertEqual(result["primary"]["right"], "rge")
        self.assertEqual(set(result["secondary_comparisons"]), {"dgwe", "ce_sum", "full_frame"})
        self.assertTrue(all(v["decision"] is None for v in result["secondary_comparisons"].values()))

    def test_unknown_missing_failure_truncation_keep_full_denominator_and_bounds(self):
        document = self.hand_cells()
        unknown(find(document, 0))
        unknown(find(document, 20, "rge"))
        document["rows"].remove(find(document, 21))
        failed = find(document, 22)
        failed.update(status="failed", failure_category="algorithm", missing_reason="SYNTHETIC_numerical_failure",
                      primary_hit=False, text=None, token_ids=None, target_metrics=None,
                      reference_metrics=None, decode_attempted=False)
        find(document, 23).update(possibly_truncated=True, primary_hit=False)
        result = a.analyze(self.manifest, document)
        p, summary = result["primary"], result["summary"]["methods"]
        self.assertEqual(p["denominator"], 100)
        self.assertEqual(p["four_cells_and_unknown"]["unknown_pairs"], 4)
        self.assertEqual(p["difference_bounds_all_n"], [.15, .19])
        self.assertIsNone(p["difference"])
        self.assertIsNone(p["ci_95"])
        self.assertIsNone(p["raw_cr2_audit"])
        self.assertEqual(p["decision"], "insufficient")
        self.assertEqual(summary["utlsa"]["rate_bounds_all_n"], [.46, .49])
        self.assertEqual(summary["utlsa"]["unknown"], 3)
        self.assertEqual(summary["utlsa"]["algorithm_failures_within_known_misses"], 1)
        self.assertEqual(summary["utlsa"]["truncated_unknown"], 1)
        self.assertEqual(summary["utlsa"]["missing_rows_within_infrastructure_unknown"], 1)
        self.assertEqual(summary["utlsa"]["target_wer"]["scorable_denominator"], 96)
        self.assertEqual(summary["rge"]["rate_bounds_all_n"], [.30, .31])
        trunc_score = result["scored_pairs"][23]["models"][a.PRIMARY_MODEL]["utlsa"]
        self.assertIsNone(trunc_score["hit"])
        self.assertTrue(trunc_score["independent_metrics"]["word_exact"])
        self.assertIs(trunc_score["provenance"]["primary_hit"], False)
        # Exhaustive completion of exactly the four unknown binary outcomes
        # reaches the reported extrema; no completed-case estimate is used.
        from itertools import product
        differences = []
        for values in product((False, True), repeat=4):
            left = [result["scored_pairs"][i]["models"][a.PRIMARY_MODEL]["utlsa"]["hit"] for i in range(100)]
            right = [result["scored_pairs"][i]["models"][a.PRIMARY_MODEL]["rge"]["hit"] for i in range(100)]
            left[0], right[20], left[21], left[23] = values
            differences.append(sum(int(x) - int(y) for x, y in zip(left, right)) / 100)
        self.assertEqual(p["difference_bounds_all_n"], [min(differences), max(differences)])

    def test_original_text_scoring_not_substrings_and_literal_raw_exact(self):
        observed = a.text_metrics(" HELLO, world's 42!", "hello world s 42")
        self.assertEqual(observed["hypothesis_words"], ["hello", "world", "s", "42"])
        self.assertTrue(observed["word_exact"])
        self.assertFalse(observed["raw_exact"])
        self.assertEqual(observed["wer"], 0.)
        self.assertEqual(a.text_metrics("prefix hello", "hello")["wer"], 1.)
        self.assertFalse(a.text_metrics("prefix hello", "hello")["word_exact"])
        self.assertEqual(a.text_metrics("a x c d", "a b c")["edit_distance"], 2)

    def test_duplicate_scientific_score_rejected_even_with_new_job_and_slot(self):
        document = synthetic_rows(self.manifest)
        duplicate = {**document["rows"][0], "slot_id": "SYNTHETIC_second_read", "job_id": "SYNTHETIC_repeat"}
        document["rows"].append(duplicate)
        with self.assertRaisesRegex(ValueError, "duplicate"):
            a.analyze(self.manifest, document)

    def test_correlated_model_summary_requires_same_candidate(self):
        document = synthetic_rows(self.manifest, models=a.MODELS)
        find(document, 0, model="base")["candidate_sha256"] = "b" * 64
        with self.assertRaisesRegex(ValueError, "same candidate"):
            a.analyze(self.manifest, document)

    def test_raw_text_metric_and_token_inconsistency_rejected(self):
        for change in ("raw_text", "word_exact", "raw_exact", "reference_words", "hypothesis_words", "edit_distance", "wer", "native_ids", "primary_hit"):
            with self.subTest(change=change):
                document = synthetic_rows(self.manifest)
                row = document["rows"][0]
                if change == "raw_text":
                    row["text"] = "Different original ASR text."
                elif change == "native_ids":
                    row["token_ids"] = [1.5]
                elif change == "primary_hit":
                    row["primary_hit"] = not row["primary_hit"]
                elif change in ("word_exact", "raw_exact"):
                    row["target_metrics"][change] = not row["target_metrics"][change]
                elif change in ("reference_words", "hypothesis_words"):
                    row["target_metrics"][change] = ["tampered"]
                else:
                    row["target_metrics"][change] += 1
                with self.assertRaises(ValueError):
                    a.analyze(self.manifest, document)

    def test_unclassified_infrastructure_cannot_be_forced_into_miss(self):
        document = synthetic_rows(self.manifest)
        row = document["rows"][0]
        unknown(row)
        row.update(status="failed", primary_hit=False)
        with self.assertRaisesRegex(ValueError, "algorithm failure"):
            a.analyze(self.manifest, document)

    def test_all_zero_constant_and_sparse_have_no_zero_width_ci(self):
        for hits_left in ([False] * 100, [True] * 100, [True] + [False] * 99):
            with self.subTest(hits=sum(hits_left)):
                hits = {m: [False] * 100 for m in a.METHODS}
                hits["utlsa"] = hits_left
                p = a.analyze(self.manifest, synthetic_rows(self.manifest, hits))["primary"]
                self.assertIsNone(p["ci_95"])
                self.assertEqual(p["decision"], "insufficient")
                self.assertTrue(p["rejection_reasons"])
                self.assertIsNotNone(p["raw_cr2_audit"])
        self.assertEqual(a.interval_decision(.10, .20), "insufficient")
        self.assertEqual(a.interval_decision(0., .10), "insufficient")
        self.assertEqual(a.interval_decision(np.nextafter(.10, 1.), .20), "support")
        self.assertEqual(a.interval_decision(0., np.nextafter(.10, 0.)), "not_at_threshold")

    def test_uses_shared_cr2_for_ten_target_design(self):
        document = synthetic_rows(self.manifest)
        pairs = self.manifest["records"]
        with patch.object(a, "OLSCR2", wraps=a.OLSCR2) as shared:
            result = a.analyze(self.manifest, document)
        self.assertEqual(shared.call_count, 4)
        x, clusters, contrast = shared.call_args_list[0].args
        self.assertEqual(x.shape, (100, 10))
        np.testing.assert_array_equal(x.sum(axis=0), np.repeat(10., 10))
        np.testing.assert_array_equal(contrast, np.repeat(.1, 10))
        self.assertEqual(len(set(clusters)), 34)
        d = np.asarray([int(find(document, i)["primary_hit"]) - int(find(document, i, "rge")["primary_hit"]) for i in range(100)])
        fit = a.OLSCR2(x, clusters, contrast).fit(d)
        raw = result["primary"]["raw_cr2_audit"]
        np.testing.assert_allclose([raw["estimate"], raw["variance"], raw["df"]], [d.mean(), fit.variance, fit.df], atol=1e-13)
        np.testing.assert_allclose(raw["covariance"], fit.covariance, atol=1e-13)
        self.assertIsNotNone(result["primary"]["ci_95"])
        self.assertEqual(Path(sys.modules[a.OLSCR2.__module__].__file__).resolve(), a.CR2_PATH.resolve())

    def test_shared_core_general_design_matches_archived_independent_author_r(self):
        # Read the existing independently executed R outputs; do not rerun R,
        # rewrite its artifacts, or present these synthetic numbers as data.
        fixture = a.CR2_PATH.parent / "validation-v3/general_full_rank_X_37_9"
        x = np.loadtxt(fixture / "x.csv", delimiter=",", skiprows=1, ndmin=2)
        y = np.loadtxt(fixture / "y.csv", delimiter=",", skiprows=1)
        contrast = np.loadtxt(fixture / "contrast.csv", delimiter=",", skiprows=1)
        with (fixture / "cluster.csv").open() as stream:
            clusters = [r["speaker"] for r in csv.DictReader(stream)]
        with (fixture / "reference_contrast.csv").open() as stream:
            ref = {k: float(v) for k, v in next(csv.DictReader(stream)).items() if k in ("Est", "SE", "df", "CI_L", "CI_U")}
        fit = a.OLSCR2(x, clusters, contrast).fit(y)
        width = fit.critical_value * fit.standard_error
        np.testing.assert_allclose([fit.estimate, fit.standard_error, fit.df, fit.estimate - width, fit.estimate + width],
            [ref[k] for k in ("Est", "SE", "df", "CI_L", "CI_U")], atol=2e-12, rtol=2e-10)
        np.testing.assert_allclose(fit.covariance,
            np.loadtxt(fixture / "reference_covariance.csv", delimiter=",", skiprows=1, ndmin=2), atol=2e-12, rtol=2e-10)

    def test_shared_core_singleton_intercept_equals_hand_sample_mean_formula(self):
        y = np.asarray([-.4, 1.8, 2., -.7, .9, 3.1, .2])
        fit = a.OLSCR2(np.ones((7, 1)), np.arange(7), [1.]).fit(y)
        self.assertAlmostEqual(fit.estimate, y.mean())
        self.assertAlmostEqual(fit.variance, np.var(y, ddof=1) / 7)
        self.assertAlmostEqual(fit.df, 6.)

    def test_manifest_design_and_synthetic_boundaries(self):
        bad = deepcopy(self.manifest)
        bad["records"][0]["speaker_id"] = "unregistered-new-speaker"
        with self.assertRaises(ValueError):
            a.validate_manifest(bad)
        bad = deepcopy(self.manifest)
        bad["records"][0]["source_utterance_id"] = bad["records"][1]["source_utterance_id"]
        with self.assertRaises(ValueError):
            a.validate_manifest(bad)
        bad = deepcopy(self.manifest)
        bad["synthetic"] = False
        with self.assertRaisesRegex(ValueError, "synthetic"):
            a.analyze(bad, synthetic_rows(self.manifest))

    def test_no_actual_primary_readouts_refused_instead_of_zero_table(self):
        for document in ({"synthetic": True, "rows": []}, synthetic_rows(self.manifest)):
            for row in document["rows"]:
                unknown(row)
            with self.assertRaisesRegex(ValueError, "unmeasured result table"):
                a.analyze(self.manifest, document)

    def test_cli_synthetic_label_hashes_and_missing_input_no_output(self):
        with tempfile.TemporaryDirectory(prefix="ls100-synthetic-analysis-") as directory:
            temp = Path(directory)
            manifest, rows, out = temp / "synthetic_manifest.json", temp / "synthetic_rows.json", temp / "synthetic_report"
            manifest.write_text(json.dumps(self.manifest))
            rows.write_text(json.dumps(synthetic_rows(self.manifest)))
            with patch("sys.stdout", new_callable=io.StringIO):
                self.assertEqual(a.main(["--manifest", str(manifest), "--rows", str(rows), "--out", str(out)]), 0)
            result = json.loads((out / "analysis.json").read_text())
            self.assertEqual(result["inputs"]["canonical_rows"]["sha256"], a.digest(rows))
            self.assertIn("SYNTHETIC_VALIDATION_ONLY", (out / "analysis.md").read_text())
            missing_out = temp / "must_not_exist"
            run = subprocess.run([sys.executable, str(a.ROOT / "analyse.py"), "--manifest", str(manifest),
                "--rows", str(temp / "absent.json"), "--out", str(missing_out)], capture_output=True, text=True, timeout=30)
            self.assertEqual(run.returncode, 2)
            self.assertFalse(missing_out.exists())


if __name__ == "__main__":
    unittest.main()
