"""Transaction tests with synthetic sealed records; zero audio/model calls."""
import importlib.util
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

HERE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ls100_selector_tested", HERE / "scripts/select_configuration.py")
selector = importlib.util.module_from_spec(spec)
spec.loader.exec_module(selector)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value))


class SelectionTransactionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name).resolve()
        self.addCleanup(self.temp.cleanup)
        self.plan = json.loads((HERE / "configs/calibration_plan.json").read_text())
        self.plan["source_manifest"] = "old_manifest.json"
        self.plan_path = self.root / "plan.json"
        write(self.plan_path, self.plan)
        self.old_pairs = []
        for i, pid in enumerate(self.plan["source_pair_ids"]):
            self.old_pairs.append({"pair_id": pid, "target_text": f"synthetic phrase {i}",
                "source_sha256": hashlib.sha256(f"source{i}".encode()).hexdigest(),
                "target_audio_sha256": hashlib.sha256(f"target{i}".encode()).hexdigest()})
        write(self.root / "old_manifest.json", {"synthetic": True, "records": self.old_pairs})
        self.index = []
        for profile in self.plan["profiles"]:
            pid, method = profile["profile_id"], profile["method"]
            stage = self.root / pid
            cfg = {"expected_pairs": 6, "methods": [method], "epsilon": .05,
                   "trajectory_budget_seconds": 600, "learning_rates": {method: profile["learning_rate"]},
                   "seeds": {method: self.plan["method_seeds"][method]},
                   "calibration_plan_sha256": selector.digest(self.plan_path), "calibration_profile_id": pid}
            pairs, rows = [], []
            for i, original in enumerate(self.old_pairs):
                pair = {"id": original["pair_id"], "target_text": original["target_text"]}
                for kind in ("source", "target"):
                    path = stage / (kind + str(i) + ".bin")
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_bytes((kind + str(i)).encode())
                    pair[kind] = {"path": path.name, "sha256": selector.digest(path)}
                pairs.append(pair)
                # UTLSA alternative wins; all other ties retain incumbent.
                n_hits = 3 if pid == "utlsa-alternative" else 2
                rows.append({"kind": "endpoint", "model": "large-v3", "endpoint_seconds": 600,
                    "pair_id": pair["id"], "method": method, "target_text": pair["target_text"],
                    "status": "complete", "text": pair["target_text"] if i < n_hits else "miss",
                    "target_metrics": {"word_exact": i < n_hits}, "possibly_truncated": False})
            write(stage / "config.json", cfg)
            write(stage / "pairs.json", {"pairs": pairs})
            write(stage / "input_seal.json", {"stage": str(stage),
                "files": {p.name: selector.digest(p) for p in stage.iterdir() if p.is_file()},
                "dependencies": {"scripts/select_configuration.py":
                    selector.digest(HERE / "scripts/select_configuration.py")}})
            candidate = stage / "generation/endpoint_manifest.json"
            write(candidate, {"synthetic": True})
            candidate_seal = stage / "generation/candidate_seal.json"
            write(candidate_seal, {"input_seal_sha256": selector.digest(stage / "input_seal.json"),
                                  "files": {"generation/endpoint_manifest.json": selector.digest(candidate)}})
            canonical = stage / "scoring/recovery-001.json"
            write(canonical, {"synthetic": True, "rows": rows,
                "input_seal_sha256": selector.digest(stage / "input_seal.json"),
                "candidate_seal_sha256": selector.digest(candidate_seal)})
            self.index.append({"profile_id": pid, "stage_dir": str(stage), "canonical_path": str(canonical)})
        self.index_path = self.root / "index.json"
        write(self.index_path, {"profiles": self.index})

    def select(self):
        return selector.select(self.plan_path, self.index_path, HERE / "configs/config.server8.json", self.root / "output")

    def test_complete_transaction_winner_ties_and_output_provenance(self):
        selected = self.select()
        self.assertEqual(selected["utlsa"]["profile_id"], "utlsa-alternative")
        for method in ("rge", "dgwe", "ce_sum", "full_frame"):
            self.assertEqual(selected[method]["profile_id"], method + "-incumbent")
        cfg = selector.read(self.root / "output/config.selected.json")
        self.assertEqual(cfg["learning_rates"]["utlsa"], .0015)
        report = selector.read(self.root / "output/selection.json")
        self.assertFalse(report["new100_model_outputs_used"])
        self.assertEqual(len(report["all_profile_results"]), 10)
        with self.assertRaises(FileExistsError):
            self.select()

    def test_modified_config_rejected_without_any_selection(self):
        stage = Path(self.index[0]["stage_dir"])
        cfg = selector.read(stage / "config.json")
        cfg["learning_rates"]["utlsa"] = 1
        write(stage / "config.json", cfg)
        with self.assertRaises(ValueError):
            self.select()
        self.assertFalse((self.root / "output").exists())

    def test_changed_candidate_file_rejected(self):
        stage = Path(self.index[0]["stage_dir"])
        (stage / "generation/endpoint_manifest.json").write_text("changed")
        with self.assertRaises(ValueError):
            self.select()

    def test_canonical_from_other_input_rejected(self):
        path = Path(self.index[0]["canonical_path"])
        raw = selector.read(path)
        raw["input_seal_sha256"] = "0" * 64
        write(path, raw)
        with self.assertRaises(ValueError):
            self.select()

    def test_unknown_output_blocks_entire_transaction(self):
        path = Path(self.index[-1]["canonical_path"])
        raw = selector.read(path)
        raw["rows"][0]["status"] = "infra_unknown"
        write(path, raw)
        with self.assertRaises(ValueError):
            self.select()
        self.assertFalse((self.root / "output").exists())


if __name__ == "__main__":
    unittest.main()
