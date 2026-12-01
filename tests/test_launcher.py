"""Launcher integration tests with a temporary, model-free fake engine.

The fake results are synthetic scheduling fixtures, never experiment evidence.
No test imports a model backend or initializes CUDA.
"""
from argparse import Namespace
from collections import Counter, defaultdict
from contextlib import redirect_stderr, redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import sys
import tempfile
import threading
import time
import unittest
from unittest.mock import patch
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from scripts import authorize as auth
from scripts import launch_experiment as launcher


class FakeEngine(launcher.CommandRunner):
    """Write only temporary JSON fixtures at the engine's documented paths."""

    def __init__(self, state):
        super().__init__(state)
        self.calls = []
        self.events = []
        self.active = Counter()
        self.peak = 0
        self.algorithm_failure = None
        self.infrastructure_once = None
        self.failed_once = False
        self.slot_unknown = False
        self.truncated = False
        self.generation_failure_cost = .2
        self.score_cost = .2

    def event(self, kind, **fields):
        with self.mutex:
            self.events.append((kind, fields))

    def engine(self, mode, entry, **options):
        stage = Path(entry["stage_dir"])
        with self.mutex:
            self.calls.append((mode, entry["name"], dict(options)))
        if mode in {"generate", "score"} and not self.gpu_enabled:
            raise AssertionError("Fake GPU command without explicit run authorization")
        if mode == "prepare":
            if stage.exists():
                raise FileExistsError(stage)
            raw = auth.read(options["config"])
            records = auth.read(options["manifest"])["records"]
            config = deepcopy(raw)
            config["branches"] = []
            for i, pair in enumerate(records):
                methods = raw["methods"]
                ordered = methods[i % len(methods):] + methods[:i % len(methods)]
                for order, method in enumerate(ordered):
                    config["branches"].append({"id": launcher.pair_id(pair) + "--" + method,
                        "pair_id": launcher.pair_id(pair), "pair_index": i, "method": method,
                        "order": order, "device": raw["devices"][i % len(raw["devices"])]})
            auth.write(stage / "config.json", config)
            auth.write(stage / "pairs.json", {"pairs": records})
            auth.write(stage / "initial-state.json", {"synthetic": True, "seed": 1})
            auth.write(stage / "input_seal.json", {"schema": 1, "stage": str(stage),
                "files": {"initial-state.json": auth.digest(stage / "initial-state.json")}})
        elif mode == "verify":
            seal = auth.read(stage / "input_seal.json")
            if seal["stage"] != str(stage):
                raise ValueError("Moved stage")
            if auth.digest(stage / "initial-state.json") != seal["files"]["initial-state.json"]:
                raise ValueError("Changed same-state initializer")
        elif mode == "generate":
            branch = next(b for b in auth.read(stage / "config.json")["branches"]
                          if b["pair_id"] == options["pair"] and b["method"] == options["method"])
            with self.mutex:
                self.active[options["device"]] += 1
                if self.active[options["device"]] != 1:
                    raise AssertionError("Two tasks share a device")
                self.peak = max(self.peak, sum(self.active.values()))
            try:
                time.sleep(.002)
                output = self.job(stage, mode, options["device"], branch,
                                  cost=self.generation_failure_cost if branch["id"] == self.infrastructure_once else .2)
                attempts = stage / "generation/trajectories" / branch["id"] / "attempts"
                index = len(list(attempts.glob("attempt-*"))) + 1
                attempt = attempts / f"attempt-{index:03d}"
                auth.write(attempt / "started.json", {"job_id": str(output), "job_output": str(output)})
                status = "failed" if branch["id"] == self.algorithm_failure else "complete"
                if branch["id"] == self.infrastructure_once and not self.failed_once:
                    self.failed_once, status = True, "infra_unknown"
                auth.write(attempt / "result.json", {"status": status, "synthetic": True})
                return 0 if status == "complete" else 1
            finally:
                with self.mutex:
                    self.active[options["device"]] -= 1
        elif mode == "seal":
            launcher.assert_closed(stage)
            cfg = auth.read(stage / "config.json")
            if not options.get("seal_unknown") and not all(launcher.terminal(stage, b) for b in cfg["branches"]):
                raise AssertionError("Seal before all registered generations")
            rows = self.slots(stage)
            auth.write(stage / "generation/score_slots.json", {"planned_slots": len(rows), "rows": rows})
            auth.write(stage / "generation/candidate_seal.json", {"schema": 1,
                "input_seal_sha256": auth.digest(stage / "input_seal.json"), "synthetic": True})
        elif mode == "score":
            if not (stage / "generation/candidate_seal.json").exists():
                raise AssertionError("Scoring before sealing")
            launcher.assert_closed(stage)
            self.job(stage, mode, options["device"], cost=self.score_cost)
            rows = self.slots(stage)
            if self.slot_unknown:
                rows[0].update(status="infra_unknown", failure_category="infrastructure")
            if self.truncated:
                rows[0]["possibly_truncated"] = True
            auth.write(stage / "scoring/raw.fake.json", {"rows": rows})
        elif mode == "recover":
            launcher.assert_closed(stage)
            rows = auth.read(stage / "scoring/raw.fake.json")["rows"] if (stage / "scoring/raw.fake.json").exists() else []
            previous = launcher.latest_canonical(stage)
            index = int(previous.stem.split("-")[-1]) + 1 if previous else 1
            auth.write(stage / f"scoring/recovery-{index:03d}.json", {"schema": 1, "synthetic": True,
                "rows": rows, "counts": dict(Counter(r["status"] for r in rows)),
                "actual_decode_attempts": len(rows), "actual_victim_queries": len(rows) // 4,
                "input_seal_sha256": auth.digest(stage / "input_seal.json")})
        else:
            raise AssertionError(mode)
        return 0

    def job(self, stage, mode, device, branch=None, *, cost=.2):
        output = stage / "jobs" / (mode + "-" + uuid.uuid4().hex)
        auth.write(output / "job.json", {"schema": 1, "job_id": str(output), "stage": str(stage),
            "mode": mode, "device": device, "budget_id": "budget-" + self.state["experiment_id"],
            "branch": branch["id"] if branch else None,
            "pair_id": branch["pair_id"] if branch else None, "method": branch["method"] if branch else None})
        auth.write(output / "internal_cost.json", {"job_id": str(output), "conservative_process_seconds": cost * .75})
        auth.write(output / "external_time.json", {"job_id": str(output), "conservative_process_seconds": cost})
        return output

    def slots(self, stage):
        cfg = auth.read(stage / "config.json")
        pairs = auth.read(stage / "pairs.json")["pairs"]
        entries = [{"id": b["id"], "kind": "endpoint", "status": launcher.branch_result(stage, b)["status"],
                    "failure_category": "algorithm" if launcher.branch_result(stage, b)["status"] == "failed" else None}
                   for b in cfg["branches"]]
        entries.extend({"id": launcher.pair_id(p) + "--source", "kind": "clean_source", "status": "complete"} for p in pairs)
        entries.extend({"id": t + "--target", "kind": "clean_target", "status": "complete"} for t in sorted({p["target_id"] for p in pairs}))
        return [{**e, "slot_id": e["id"] + "--" + m, "model": m, "possibly_truncated": False}
                for m in ("base", "small", "medium", "large-v3") for e in entries]

    def command(self, argv, label, *, gpu=False):
        self.calls.append((label, None, {"argv": argv}))
        if label == "select-configuration":
            option = lambda name: Path(argv[argv.index(name) + 1])
            index, plan = auth.read(option("--index")), auth.read(option("--plan"))
            for entry in index["profiles"]:
                if not launcher.scores_complete(entry["stage_dir"], Path(entry["canonical_path"])):
                    raise AssertionError("Selection before calibration scores")
            config = auth.read(option("--base-config"))
            config["configuration_status"] = "selected_from_two_registered_olddev_LR_candidates_not_global_optimum"
            auth.write(option("--out") / "config.selected.json", config)
            auth.write(option("--out") / "selection.json", {
                "plan_sha256": auth.digest(option("--plan")), "index_sha256": auth.digest(option("--index")),
                "new100_model_outputs_used": False})
        elif label == "analyse-formal":
            output = Path(argv[argv.index("--out") + 1])
            auth.write(output / "analysis.json", {"synthetic": True})
        else:
            raise AssertionError(label)
        return 0


class LauncherTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="SYNTHETIC-launcher-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.work = self.root / "work"
        self.config = self.root / "config.json"
        self.manifest = self.root / "manifest.json"
        self.plan = self.root / "plan.json"
        self.protocol = self.root / "protocol.md"
        self.models = self.root / "models.json"
        base = auth.read(ROOT / "configs/config.server8.json")
        auth.write(self.config, base)
        self.protocol.write_text("Synthetic CPU fixture; no actual model results.\n")
        auth.write(self.models, {m: str(self.root / ("fake-model-" + m)) for m in ("base", "small", "medium", "large-v3")})
        records = [{"pair_id": f"synthetic-new-{i:03d}", "target_id": f"target-{i % 10:02d}"} for i in range(100)]
        old = [{"pair_id": f"synthetic-old-{i:02d}", "target_id": f"old-target-{i:02d}"} for i in range(6)]
        auth.write(self.manifest, {"synthetic": True, "records": records})
        auth.write(self.root / "old.json", {"synthetic": True, "records": old})
        plan = {"source_manifest": "old.json", "source_pair_ids": [r["pair_id"] for r in old],
                "epsilon": .05, "trajectory_budget_seconds": 600., "score_hard_limit_seconds": 240.,
                "method_seeds": base["method_seeds"],
                "profiles": [{"profile_id": m + ("-inc" if incumbent else "-alt"), "method": m,
                              "incumbent": incumbent, "learning_rate": base["learning_rates"][m] * (1 if incumbent else .5)}
                             for m in launcher.METHODS for incumbent in (True, False)]}
        auth.write(self.plan, plan)
        self.args = Namespace(work_dir=self.work, experiment_id="synthetic-experiment", models_config=self.models,
                              config=self.config, manifest=self.manifest, protocol=self.protocol,
                              calibration_plan=self.plan, skip_calibration=None)

    def state(self, *, skip=False):
        args = deepcopy(self.args)
        args.skip_calibration = skip
        state = launcher.experiment_spec(args)
        launcher.save_state(state)
        return state

    def cli(self, command, *extra):
        return [command, "--work-dir", str(self.work), "--experiment-id", self.args.experiment_id,
                "--models-config", str(self.models), "--config", str(self.config),
                "--manifest", str(self.manifest), "--protocol", str(self.protocol),
                "--calibration-plan", str(self.plan), *extra]

    def test_prepare_and_status_are_cpu_only_no_formal_preview_or_approval(self):
        state = self.state()
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        self.assertEqual(Counter(c[0] for c in runner.calls), {"prepare": 10, "verify": 10})
        formal = state["stages"][-1]
        self.assertFalse(Path(formal["stage_dir"]).exists())
        self.assertFalse((Path(state["experiment_dir"]) / "operator-budget.json").exists())
        self.assertFalse((Path(state["experiment_dir"]) / "authorization").exists())
        self.assertFalse(runner.gpu_enabled)
        report = launcher.status(state)
        self.assertTrue(all(s["actual_jobs"] == 0 for s in report["stages"]))
        self.assertTrue(all(s["scoring_counts"] is None for s in report["stages"]))
        self.assertEqual(launcher.describe_plan(state)["required_new_gpu_hours_at_registered_caps"], 221.)

    def test_default_cli_refuses_missing_data_and_insufficient_budget_before_children(self):
        self.manifest.unlink()
        with patch.object(launcher, "CommandRunner") as process, redirect_stderr(io.StringIO()):
            self.assertEqual(launcher.main(self.cli("prepare")), 2)
            process.assert_not_called()
        self.set_records_again()
        with patch.object(launcher, "CommandRunner") as process, redirect_stderr(io.StringIO()) as error:
            self.assertEqual(launcher.main(self.cli("run", "--budget-gpu-hours", "220", "--previous-gpu-hours", "28.51")), 2)
            self.assertIn("221.000000", error.getvalue())
            process.return_value.engine.assert_not_called()
        self.assertFalse(list(self.work.rglob("release.json")))
        with redirect_stderr(io.StringIO()):
            self.assertEqual(launcher.main(self.cli("run")), 2)

    def set_records_again(self):
        auth.write(self.manifest, {"records": [{"pair_id": f"synthetic-new-{i:03d}", "target_id": f"target-{i % 10:02d}"} for i in range(100)]})

    def test_dry_run_creates_no_files_and_needs_no_model_download(self):
        self.models.unlink()
        args = self.cli("dry-run")
        with redirect_stdout(io.StringIO()) as output:
            self.assertEqual(launcher.main(args), 0)
        self.assertEqual(json.loads(output.getvalue())["required_new_gpu_hours_at_registered_caps"], 221.)
        self.assertFalse(self.work.exists())

    def test_full_fake_workflow_all_500_seal_before_score_and_eight_serial_queues(self):
        state = self.state()
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        runner.algorithm_failure = "synthetic-new-000--utlsa"
        report = launcher.run_experiment(state, runner, 230., 28.51)
        self.assertTrue(report["complete"])
        self.assertEqual(runner.peak, 8)
        formal = state["stages"][-1]
        names = [c[0] for c in runner.calls]
        formal_calls = [(i, c) for i, c in enumerate(runner.calls) if c[1] == formal["name"]]
        generations = [(i, c) for i, c in formal_calls if c[0] == "generate"]
        self.assertEqual(len(generations), 500)
        seal_at = next(i for i, c in formal_calls if c[0] == "seal")
        score_at = next(i for i, c in formal_calls if c[0] == "score")
        self.assertLess(max(i for i, _ in generations), seal_at)
        self.assertLess(seal_at, score_at)
        select_at = names.index("select-configuration")
        formal_prepare = next(i for i, c in formal_calls if c[0] == "prepare")
        self.assertLess(select_at, formal_prepare)
        self.assertEqual(sum(c[0] == "score" for c in runner.calls[:select_at]), 10)
        cfg = auth.read(Path(formal["stage_dir"]) / "config.json")
        expected = {device: [b["id"] for b in queue] for device, queue in launcher.queues_for(cfg).items()}
        actual = defaultdict(list)
        for _, call in generations:
            actual[call[2]["device"]].append(call[2]["pair"] + "--" + call[2]["method"])
        self.assertEqual(dict(actual), expected)
        canonical = auth.read(formal["canonical_path"])
        self.assertEqual(len(canonical["rows"]), 2440)
        self.assertEqual(canonical["counts"]["failed"], 4)
        budget = report["budget"]
        self.assertAlmostEqual(budget["total_budget_gpu_seconds"] / 3600., 258.51)
        self.assertAlmostEqual(budget["charged_before_gpu_seconds"] / 3600., 28.51)
        # Internal/external costs for one process use max; eight devices add.
        self.assertAlmostEqual(report["charged_new_gpu_hours"], 571 * .2 / 3600.)
        release = auth.read(Path(state["experiment_dir"]) / "authorization" / formal["name"] / "release.json")
        self.assertEqual(release["owner"], "operator")
        self.assertNotIn("independent_review", release)
        self.assertEqual(auth.read(release["preflight"]["path"])["kind"], "automatic_schema_and_hash_checks")

    def test_complete_resume_does_not_rerun_or_reset_history(self):
        state = self.state(skip=True)
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        launcher.run_experiment(state, runner, 230., 28.51)
        before = sum(c[0] in {"generate", "score", "prepare"} for c in runner.calls)
        state = launcher.load_state(self.work, state["experiment_id"])
        initializer = Path(state["stages"][0]["stage_dir"]) / "initial-state.json"
        initial_hash = auth.digest(initializer)
        launcher.run_experiment(state, runner, 230., 28.51)
        self.assertEqual(sum(c[0] in {"generate", "score", "prepare"} for c in runner.calls), before)
        self.assertEqual(auth.digest(initializer), initial_hash)
        with self.assertRaisesRegex(ValueError, "cannot reset"):
            launcher.run_experiment(state, runner, 230., 0.)
        self.assertIn("not_selected_best", state["configuration_status"])

    def test_unknown_pauses_recovers_and_same_state_resumes_once(self):
        state = self.state(skip=True)
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        runner.infrastructure_once = "synthetic-new-000--utlsa"
        with self.assertRaises(launcher.PauseExperiment):
            launcher.run_experiment(state, runner, 230., 28.51)
        stage = Path(state["stages"][0]["stage_dir"])
        self.assertFalse((stage / "generation/candidate_seal.json").exists())
        self.assertFalse(any(c[0] == "score" for c in runner.calls))
        self.assertIsNotNone(launcher.latest_canonical(stage))
        before = len([c for c in runner.calls if c[0] == "generate"])
        initial_hash = auth.digest(stage / "initial-state.json")
        runner.cancelled.clear()
        report = launcher.run_experiment(state, runner, 230., 28.51)
        self.assertTrue(report["complete"])
        self.assertEqual(auth.digest(stage / "initial-state.json"), initial_hash)
        self.assertEqual(len([c for c in runner.calls if c[0] == "generate"]), 501)
        self.assertGreater(before, 0)
        self.assertAlmostEqual(report["charged_new_gpu_hours"], 502 * .2 / 3600.)

    def test_score_exit_zero_with_unknown_rows_pauses_without_analysis(self):
        state = self.state(skip=True)
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        runner.slot_unknown = True
        with self.assertRaisesRegex(launcher.PauseExperiment, "Scoring remains incomplete"):
            launcher.run_experiment(state, runner, 230., 28.51)
        report = launcher.status(state)
        self.assertEqual(report["stages"][0]["scoring_counts"]["infra_unknown"], 1)
        self.assertFalse(report["complete"])
        self.assertFalse(any(c[0] == "analyse-formal" for c in runner.calls))

    def test_formal_score_budget_exhausted_keeps_unknown_and_runs_full_analysis(self):
        state = self.state(skip=True)
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        runner.slot_unknown, runner.score_cost = True, 7200.
        report = launcher.run_experiment(state, runner, 230., 28.51)
        self.assertTrue(report["complete"])
        stage = report["stages"][0]
        self.assertEqual(stage["scoring_counts"]["infra_unknown"], 1)
        self.assertFalse(stage["scores_complete"])
        self.assertTrue(stage["scoring_finalized"])
        self.assertEqual(len(auth.read(stage["canonical_path"])["rows"]), 2440)
        self.assertTrue(any(c[0] == "analyse-formal" for c in runner.calls))
        before = sum(c[0] == "score" for c in runner.calls)
        launcher.run_experiment(state, runner, 230., 28.51)
        self.assertEqual(sum(c[0] == "score" for c in runner.calls), before)

    def test_formal_truncated_completed_read_is_not_queried_again(self):
        state = self.state(skip=True)
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        runner.truncated = True
        report = launcher.run_experiment(state, runner, 230., 28.51)
        self.assertTrue(report["complete"])
        self.assertFalse(report["stages"][0]["scores_complete"])
        self.assertTrue(report["stages"][0]["scoring_finalized"])
        self.assertTrue(auth.read(report["stages"][0]["canonical_path"])["rows"][0]["possibly_truncated"])
        self.assertLess(launcher.score_remaining(state["stages"][0]["stage_dir"]), 7200.)
        self.assertEqual(sum(c[0] == "score" for c in runner.calls), 1)

    def test_formal_generation_exhausted_unknown_seals_without_becoming_algorithm_failure(self):
        state = self.state(skip=True)
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        runner.infrastructure_once = "synthetic-new-000--utlsa"
        runner.generation_failure_cost = 1499.5
        report = launcher.run_experiment(state, runner, 230., 28.51)
        self.assertTrue(report["complete"])
        self.assertEqual(report["stages"][0]["generation_counts"], {"infra_unknown": 1, "complete": 499})
        self.assertEqual(report["stages"][0]["scoring_counts"]["infra_unknown"], 4)
        seal = next(c for c in runner.calls if c[0] == "seal")
        self.assertTrue(seal[2]["seal_unknown"])
        self.assertEqual(sum(c[0] == "generate" for c in runner.calls), 500)
        self.assertEqual(sum(c[0] == "score" for c in runner.calls), 1)

    def test_calibration_unknown_or_truncated_blocks_selection_even_at_cap(self):
        state = self.state()
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        runner.truncated, runner.score_cost = True, 240.
        with self.assertRaises(launcher.PauseExperiment):
            launcher.run_experiment(state, runner, 230., 28.51)
        self.assertFalse(any(c[0] == "select-configuration" for c in runner.calls))
        self.assertFalse(Path(state["stages"][-1]["stage_dir"]).exists())

    def test_unclosed_guard_and_existing_incomplete_stage_never_overwrite(self):
        state = self.state(skip=True)
        entry = state["stages"][0]
        stage = Path(entry["stage_dir"])
        stage.mkdir(parents=True)
        marker = stage / "preserve.txt"
        marker.write_text("Unrelated prior evidence")
        runner = FakeEngine(state)
        with self.assertRaisesRegex(ValueError, "cannot be overwritten"):
            launcher.prepare_cpu(state, runner)
        self.assertEqual(marker.read_text(), "Unrelated prior evidence")
        self.assertFalse(runner.calls)
        job = stage / "jobs/open/job.json"
        auth.write(job, {"job_id": "open", "mode": "generate"})
        with self.assertRaisesRegex(launcher.PauseExperiment, "Unclosed guard"):
            launcher.assert_closed(stage)
        self.assertFalse((stage / "generation/candidate_seal.json").exists())

    def test_post_work_hardware_failure_overrides_written_complete_result(self):
        state = self.state(skip=True)
        runner = FakeEngine(state)
        launcher.prepare_cpu(state, runner)
        stage = Path(state["stages"][0]["stage_dir"])
        cfg = auth.read(stage / "config.json")
        branch = cfg["branches"][0]
        output = runner.job(stage, "generate", branch["device"], branch, cost=1499.5)
        attempt = stage / "generation/trajectories" / branch["id"] / "attempts/attempt-001"
        auth.write(attempt / "started.json", {"job_id": str(output), "job_output": str(output)})
        auth.write(attempt / "result.json", {"status": "complete", "synthetic": True})
        auth.write(output / "worker_failure.json", {"job_id": str(output), "phase": "after_work_hardware",
            "post_work_hardware_check_failed": True, "status": "infra_unknown"})
        self.assertIsNone(launcher.terminal(stage, branch))
        self.assertEqual(launcher.branch_result(stage, branch)["reason"], "registered_hardware_validation_failed_after_work")
        auth.write(attempt / "recovered_interruption.json", {"status": "infra_unknown",
            "reason": "registered_hardware_validation_failed_after_work", "post_work_hardware_check_failed": True,
            "remaining_trajectory_seconds": .5})
        self.assertEqual(launcher.branch_result(stage, branch)["remaining_trajectory_seconds"], .5)
        self.assertTrue(launcher.branch_exhausted(stage, branch, cfg))
        self.assertEqual(auth.read(attempt / "result.json")["status"], "complete")

    def test_command_runner_logs_stdout_stderr_and_rejects_gpu_without_budget(self):
        state = self.state(skip=True)
        runner = launcher.CommandRunner(state)
        with redirect_stdout(io.StringIO()):
            self.assertEqual(runner.command([sys.executable, "-c", "import sys; print('cpu stdout'); print('cpu stderr', file=sys.stderr)"], "cpu-fixture"), 0)
        logs = Path(state["experiment_dir"]) / "logs"
        self.assertIn("cpu stdout", next(logs.glob("*.stdout.log")).read_text())
        self.assertIn("cpu stderr", next(logs.glob("*.stderr.log")).read_text())
        with patch.object(launcher.subprocess, "Popen") as child:
            with self.assertRaisesRegex(ValueError, "explicit run budget"):
                runner.engine("generate", state["stages"][0], pair="synthetic-new-000", method="utlsa")
            child.assert_not_called()


if __name__ == "__main__":
    unittest.main()
