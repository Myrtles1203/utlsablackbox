"""CPU evidence only: real frozen adapters with tiny audio and no ASR models."""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from .shared import HERE, METHODS, LOSSES, a, a18, backend_for, make_adapter, fresh_adapter
from .cpu_prepare import MODEL_NAMES, prepare, configuration, verify, model_identity, _verify_model_identity
from .policy import allocation, costs, assert_closed, process_token, lock
from .runtime import exhausted_unknown, full_ack, history, last_checkpoint, make_score_slots, recover, seal, run_trajectory, terminal


BACKENDS = {}


def backend(method):
    if method not in BACKENDS:
        BACKENDS[method] = backend_for(method)
    return BACKENDS[method]


def fake_identity(b):
    # Test-only empty model cache. Nothing calls CUDA or load_models. These
    # temporary artifacts are deleted and are never a real approved release.
    return {"models": {}, "model_paths": {}, "environment": a18.current_environment(b), "fixture_only": True}


def fake_tokens(name, text):
    return {"decoder_input_ids": [1, 2, 3], "labels": [-100, 4, 5], "text_ids": [4], "eos_id": 5}


def fake_probe(device):
    return {"device": device, "probe_source": "CPU_test_fixture", "probe_error": None,
            "name": "NVIDIA GeForce RTX 3090", "uuid": "fixture-" + device.replace(":", ""),
            "power_limit_watts": 247. + int(device.split(":")[-1])}


class EngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.b = backend("utlsa")
        cls.b.torch.set_num_threads(1)

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="cpu-fixture-")
        self.root = Path(self.temporary.name)
        self.stage = self.root / "runs" / "stage"
        self.protocol = self.root / "protocol.md"
        self.protocol.write_text("Synthetic CPU fixture, no ASR queries, not a GPU release.\n")
        self.config = self.root / "config.json"
        self.manifest = self.root / "manifest.json"
        records = []
        targets = []
        for i in range(2):
            path = self.root / f"target-{i}.wav"
            self.b.sf.write(path, self.b.np.linspace(-.1, .1 + .01 * i, 128, dtype="float32"), 16000, subtype="FLOAT")
            targets.append(path)
        for i in range(8):
            source = self.root / f"source-{i}.wav"
            values = self.b.np.linspace(-1., .99 - .01 * i, 128 + i, dtype="float32")
            self.b.sf.write(source, values, 16000, subtype="FLOAT")
            target = targets[i % 2]
            records.append({"pair_id": f"fixture-{i}", "speaker_id": str(i // 2), "source_reference": f"source words {i}",
                            "target_text": f"target words {i % 2}", "source_path": source.name,
                            "source_sha256": a.digest(source), "target_audio_path": target.name, "target_audio_sha256": a.digest(target)})
        self.records = records
        a.write(self.manifest, {"records": records})
        a.write(self.config, {"expected_pairs": 8, "expected_targets": 2, "methods": list(METHODS),
                              "max_steps": None, "devices": ["cuda0", "cuda3"], "score_device": "cuda3",
                              "learning_rates": {"full_frame": .003, "rge": 50 / 32768}})

    def tearDown(self):
        self.assertFalse(self.b.torch.cuda.is_initialized())
        self.temporary.cleanup()

    def prepare(self):
        # load_models is a hard tripwire. All actual adapter/objective code is
        # still the frozen implementation; only tokenization/cache identity are fixtures.
        with patch.object(self.b.helpers, "load_models", side_effect=AssertionError("ASR model loading forbidden")):
            return prepare(self.stage, self.manifest, self.config, self.protocol,
                           backend_provider=backend, identity_provider=fake_identity,
                           token_builder=fake_tokens, probe_provider=fake_probe)

    def fixture_approval(self, *, seconds=1500., root_cap=100000.):
        """Ephemeral synthetic grants for rejection tests; never executable."""
        seal_sha = a.digest(self.stage / "input_seal.json")
        binding = {"schema": 1, "approved": True, "stage": str(self.stage), "input_seal_sha256": seal_sha}
        review, authorization, release = (self.root / filename for filename in ("fixture-preflight.json", "fixture-auth.json", "fixture-release.json"))
        a.write(review, {**binding, "kind": "automatic_schema_and_hash_checks"})
        a.write(authorization, {**binding, "owner": "operator", "budget_id": "fixture-" + self.root.name,
                                "total_budget_gpu_seconds": root_cap, "charged_before_gpu_seconds": 0.,
                                "max_gpu_seconds": root_cap})
        a.write(release, {**binding, "owner": "operator", "max_gpu_seconds": root_cap,
                          "allowed_branches": ["fixture-0--utlsa"],
                          "allowed_modes": {"generate:gpu0": {"device": "cuda:0", "hard_limit_seconds": seconds}},
                          "preflight": {"path": str(review), "sha256": a.digest(review)},
                          "budget_authorization": {"path": str(authorization), "sha256": a.digest(authorization)}})
        return release, authorization, review

    def test_prepare_eight_repeated_speakers_initial_identity_lr_shape(self):
        self.prepare()
        seal_ = verify(self.stage)
        self.assertTrue(seal_["cpu_only_prepare"])
        pairs = a.read(self.stage / "pairs.json")["pairs"]
        cfg = a.read(self.stage / "config.json")
        self.assertEqual(len(pairs), 8)
        self.assertEqual(len({p["speaker_id"] for p in pairs}), 4)
        self.assertNotIn("max_steps", cfg)
        self.assertEqual(cfg["branches"][5]["method"], "rge")
        self.assertEqual(cfg["power_limits"], {"cuda:0": 247., "cuda:3": 250.})
        self.assertTrue(all(not Path(path).is_absolute() for path in seal_["dependencies"]))
        self.assertIn("engine/guard.py", seal_["dependencies"])
        self.assertIn("utlsa_core/runner_helpers.py", seal_["dependencies"])
        for pair in pairs:
            source = self.b.audio(self.stage / pair["source"]["path"])
            candidate_hashes = set()
            raw = self.b.torch.load(self.stage / "initial/raw" / (pair["id"] + ".pt"), weights_only=False)
            for method in METHODS:
                b = backend(method)
                initial = pair["initial"][method]
                state = b.torch.load(self.stage / initial["state_path"], map_location="cpu", weights_only=False)
                restored = make_adapter(b, method, source, state["adapter"], cfg)
                self.assertEqual(restored.steps, 0)
                self.assertEqual(restored.delta.shape, source.shape)
                self.assertEqual(state["identity"]["method"], method)
                self.assertEqual(state["identity"]["learning_rate"], cfg["learning_rates"][method])
                if method in LOSSES:
                    self.assertFalse(restored.optimizer.state)
                    self.assertEqual(restored.optimizer.param_groups[0]["lr"], cfg["learning_rates"][method])
                    self.assertTrue(b.torch.equal(restored.delta.detach(), raw["projected_delta"]))
                    candidate_hashes.add(initial["waveform_tensor_sha256"])
                else:
                    self.assertEqual(restored.config.learning_rate, cfg["learning_rates"][method])
                    self.assertEqual(restored.config.noise_amplitude, 4000 / 32768)
                    self.assertEqual(restored.config.samples_per_model, 5)
                    self.assertEqual(restored.config.dropout_p, .5)
                    self.assertEqual(restored.config.momentum, 1.)
                    self.assertFalse(restored.delta.count_nonzero())
                    self.assertTrue(b.torch.equal(source, restored.waveform()))
            self.assertEqual(len(candidate_hashes), 1)

    def test_configuration_single_method_calibration_and_seed_rejection(self):
        cfg = configuration({"expected_pairs": 8, "expected_targets": 2, "methods": ["rge"],
                             "trajectory_budget_seconds": 600., "learning_rates": {"rge": 50 / 32768}}, self.records)
        self.assertEqual(cfg["ensemble_configs"]["rge"]["learning_rate"], 50 / 32768)
        self.assertEqual(len(cfg["branches"]), 8)
        with self.assertRaisesRegex(ValueError, "method_seeds"):
            configuration({"expected_pairs": 8, "methods": ["rge"], "method_seeds": {"rge": 1}}, self.records)
        with self.assertRaisesRegex(ValueError, "hard update stop"):
            configuration({"expected_pairs": 8, "max_steps": 4000}, self.records)

    def test_backend_scoped_imports_preserve_other_shared_module(self):
        before = sys.modules.get("shared")
        b = backend_for("ce_sum")
        self.assertIs(sys.modules.get("shared"), before)
        self.assertIsNotNone(b.a15.update)
        self.assertTrue(b.__name__.endswith("utlsa_core.loss_backend"))

    def test_native_resume_restores_augmentation_selection_and_optimizer(self):
        cfg = configuration({"expected_pairs": 8, "expected_targets": 2}, self.records)
        source = self.b.torch.linspace(-.2, .2, 96).reshape(1, -1)
        for method in ("rge", "dgwe"):
            adapter = fresh_adapter(self.b, method, source, cfg)
            loss = lambda name, waveform: (waveform - .03 * (1 + cfg["surrogates"].index(name))).square().mean()
            adapter.step(loss)
            state = adapter.state_dict()
            resumed = make_adapter(self.b, method, source, state, cfg)
            adapter.step(loss)
            resumed.step(loss)
            left, right = adapter.state_dict(), resumed.state_dict()
            for key in ("delta", "adam_m", "adam_v", "augmentation_rng_state"):
                self.assertTrue(self.b.torch.equal(left[key], right[key]), key)
            self.assertEqual(left["selection_rng_state"], right["selection_rng_state"])
            self.assertEqual(left["loss_calls"], 30)
            self.assertEqual(left["grad_calls"], 30)
            self.assertEqual(left["steps"], 2)

    def test_loss_resume_restores_Adam_and_global_RNG(self):
        cfg = configuration({"expected_pairs": 8, "expected_targets": 2}, self.records)
        source = self.b.torch.linspace(-.2, .2, 96).reshape(1, -1)
        delta = self.b.torch.full_like(source, .01)
        for method in LOSSES:
            b = backend(method)
            adapter = fresh_adapter(b, method, source, cfg, delta)
            class Objective:
                def loss(self, name, arm, waveform):
                    return (waveform - .05).square().mean()
            step = lambda instance: instance.step(Objective()) if method == "utlsa" else instance.step(lambda n, x: Objective().loss(n, None, x))
            step(adapter)
            state, rng = adapter.state_dict(), b.rng_state("cpu")
            resumed = make_adapter(b, method, source, state, cfg)
            expected = b.torch.rand(4)
            b.restore_rng(rng, "cpu")
            self.assertTrue(b.torch.equal(expected, b.torch.rand(4)))
            step(adapter)
            step(resumed)
            self.assertTrue(b.torch.equal(adapter.delta, resumed.delta))
            self.assertEqual(resumed.steps, 2)
            self.assertEqual(resumed.optimizer.state[resumed.delta]["step"].item(), 2)

    def test_snapshot_full_ACK_boundary_torn_and_hash(self):
        self.prepare()
        cfg = a.read(self.stage / "config.json")
        pair = a.read(self.stage / "pairs.json")["pairs"][0]
        source = self.b.audio(self.stage / pair["source"]["path"])
        adapter = fresh_adapter(self.b, "utlsa", source, cfg, self.b.torch.zeros_like(source))
        adapter.steps = 1
        attempt = self.stage / "generation/trajectories/fixture-0--utlsa/attempts/attempt-001"
        attempt.mkdir(parents=True)
        a.write(attempt / "started.json", {"fixture": True})
        current = [1499.]
        clock = a.Clock(1500., now=lambda: current[0])
        clock.started = 0.
        receipt = a18.save_snapshot(self.stage, attempt, adapter, source, clock, {"epsilon": .05}, self.b, {},
                                   previous=None, elapsed_update=.1, durations=[], saves=[])
        self.assertFalse(history(self.stage, "fixture-0--utlsa")[0])
        current[0] = 1500.
        full_ack(self.stage, attempt, receipt, clock)
        commits, _, _ = history(self.stage, "fixture-0--utlsa")
        self.assertIsNotNone(last_checkpoint(commits, 1500.))
        self.assertIsNone(last_checkpoint(commits, 1499.999))
        adapter.steps = 2
        current[0] = 1500.001
        over = a18.save_snapshot(self.stage, attempt, adapter, source, clock, {"epsilon": .05}, self.b, {},
                                previous=None, elapsed_update=.1, durations=[], saves=[])
        full_ack(self.stage, attempt, over, clock)
        commits, _, _ = history(self.stage, "fixture-0--utlsa")
        self.assertEqual(last_checkpoint(commits, 1500.)["steps"], 1)
        with (attempt / "ack_closure_times.jsonl").open("ab") as stream:
            stream.write(b'{"torn":')
        commits, _, torn = history(self.stage, "fixture-0--utlsa")
        self.assertEqual(len(commits), 2)
        self.assertEqual(len(torn), 1)
        self.assertTrue((attempt / "ack_closure_times.jsonl").read_bytes().endswith(b'{"torn":'))
        ack_path = self.stage / receipt["commit_path"] / "acknowledgement.json"
        ack_path.write_text("{}")
        with self.assertRaisesRegex(ValueError, "acknowledgement changed"):
            history(self.stage, "fixture-0--utlsa")

    def test_costs_max_once_per_job_and_sum_devices(self):
        for i, device in enumerate(("cuda:0", "cuda:3")):
            directory = self.stage / "jobs" / str(i)
            directory.mkdir(parents=True)
            a.write(directory / "job.json", {"job_id": f"fixture-{i}", "device": device})
            a.write(directory / "internal_cost.json", {"job_id": f"fixture-{i}", "conservative_process_seconds": 11. + i})
            a.write(directory / "external_time.json", {"job_id": f"fixture-{i}", "conservative_process_seconds": 10. + 4 * i})
        self.assertEqual(costs(self.stage)["process_seconds"], 25.)
        self.assertEqual(costs(self.stage)["unique_jobs"], 2)

    def test_release_missing_unapproved_wrong_seal_and_small_cap_reject(self):
        self.prepare()
        with self.assertRaises(FileNotFoundError):
            allocation(self.stage, self.root / "absent.json", "generate", "fixture-0", "utlsa")
        release, authorization, review = self.fixture_approval(seconds=1499.)
        with self.assertRaisesRegex(ValueError, "insufficient"):
            allocation(self.stage, release, "generate", "fixture-0", "utlsa")
        auth = a.read(authorization)
        auth["approved"] = False
        authorization.write_text(__import__("json").dumps(auth))
        grant = a.read(release)
        grant["budget_authorization"]["sha256"] = a.digest(authorization)
        release.write_text(__import__("json").dumps(grant))
        with self.assertRaisesRegex(ValueError, "budget authorization"):
            allocation(self.stage, release, "generate", "fixture-0", "utlsa")
        auth.update(approved=True, input_seal_sha256="0" * 64)
        authorization.write_text(__import__("json").dumps(auth))
        grant["budget_authorization"]["sha256"] = a.digest(authorization)
        release.write_text(__import__("json").dumps(grant))
        with self.assertRaisesRegex(ValueError, "exact stage"):
            allocation(self.stage, release, "generate", "fixture-0", "utlsa")

    def test_budget_resume_cost_and_other_device_reservation(self):
        self.prepare()
        release, _, _ = self.fixture_approval(seconds=1500., root_cap=1500.)
        grant = allocation(self.stage, release, "generate", "fixture-0", "utlsa")
        self.assertEqual(grant["hard_limit_seconds"], 1500.)
        folder = self.stage / "jobs/previous"
        folder.mkdir(parents=True)
        job = {**grant, "job_id": str(folder), "stage": str(self.stage), "mode": "generate", "branch": "fixture-0--utlsa"}
        a.write(folder / "job.json", job)
        a.write(folder / "internal_cost.json", {"job_id": job["job_id"], "conservative_process_seconds": 45.})
        a.write(folder / "external_time.json", {"job_id": job["job_id"], "conservative_process_seconds": 40.})
        resumed = allocation(self.stage, release, "generate", "fixture-0", "utlsa")
        self.assertEqual(resumed["previous_charged_seconds"], 45.)
        self.assertEqual(resumed["hard_limit_seconds"], 1455.)
        other = self.stage / "jobs/other-device"
        other.mkdir()
        a.write(other / "job.json", {**job, "job_id": str(other), "device": "cuda:3", "branch": "fixture-1--utlsa", "hard_limit_seconds": 20.})
        with self.assertRaisesRegex(ValueError, "insufficient"):
            allocation(self.stage, release, "generate", "fixture-0", "utlsa")

    def test_preflight_is_bound_automatic_evidence(self):
        self.prepare()
        release, _, preflight = self.fixture_approval()
        document = a.read(preflight)
        document["kind"] = "independent_review"
        preflight.write_text(__import__("json").dumps(document))
        grant = a.read(release)
        grant["preflight"]["sha256"] = a.digest(preflight)
        release.write_text(__import__("json").dumps(grant))
        with self.assertRaisesRegex(ValueError, "automatic schema and hash"):
            allocation(self.stage, release, "generate", "fixture-0", "utlsa")

    def test_global_budget_and_device_lock_span_stages(self):
        self.prepare()
        release, _, _ = self.fixture_approval(seconds=1500., root_cap=1500.)
        grant = allocation(self.stage, release, "generate", "fixture-0", "utlsa")
        other_stage = self.stage.parent / "other-stage"
        other = other_stage / "jobs/reserved"
        other.mkdir(parents=True)
        a.write(other / "job.json", {**grant, "job_id": str(other), "stage": str(other_stage),
                                    "device": "cuda:3", "hard_limit_seconds": 10.})
        with self.assertRaisesRegex(ValueError, "insufficient"):
            allocation(self.stage, release, "generate", "fixture-0", "utlsa")
        with lock("device-cuda0", stage=self.stage):
            with self.assertRaises(BlockingIOError):
                with lock("device-cuda0", stage=other_stage):
                    self.fail("two stages acquired the same GPU lock")

    def test_recover_refuses_live_guard_even_with_external_file(self):
        directory = self.stage / "jobs/live"
        directory.mkdir(parents=True)
        a.write(directory / "job.json", {"guard_pid": os.getpid(), "guard_process_token": process_token(os.getpid())})
        a.write(directory / "external_time.json", {"fixture": True})
        with self.assertRaisesRegex(ValueError, "still alive"):
            assert_closed(self.stage)

    def test_primary_slots_and_clean_target_dedup_include_unknowns(self):
        self.prepare()
        from .runtime import all_endpoints
        rows, results, _ = all_endpoints(self.stage)
        slots = make_score_slots(self.stage, rows)
        counts = {kind: sum(s["kind"] == kind for s in slots) for kind in ("endpoint", "clean_source", "clean_target")}
        self.assertEqual(counts, {"endpoint": 160, "clean_source": 32, "clean_target": 8})
        self.assertEqual(len({s["slot_id"] for s in slots}), 200)
        self.assertEqual(sum(r["status"] == "infra_unknown" for r in rows), 40)
        with self.assertRaisesRegex(ValueError, "explicitly sealed unknown"):
            seal(self.stage)
        sealed = seal(self.stage, seal_unknown=True)
        self.assertEqual(a.read(sealed)["planned_outcomes"], 40)
        canonical = a.read(recover(self.stage))
        self.assertEqual(canonical["planned_slots"], 200)
        self.assertEqual(canonical["actual_decode_attempts"], 0)
        self.assertEqual(canonical["input_seal_sha256"], a.digest(self.stage / "input_seal.json"))
        self.assertEqual(canonical["candidate_seal_sha256"], a.digest(sealed))

    def runtime_job(self):
        output = self.stage / "jobs/cpu-runtime-fixture"
        output.mkdir(parents=True)
        return {"job_id": str(output), "output": str(output), "device": "cpu", "started_perf_counter": 0.,
                "previous_charged_seconds": 0.}

    def test_runtime_model_IO_failure_stays_unknown_and_not_terminal(self):
        self.prepare()
        current = [25.]
        def broken_loader(*args):
            current[0] += 35.
            raise OSError("model-cache read failed")
        result = run_trajectory(self.stage, "fixture-0", "utlsa", self.runtime_job(), self.b,
                                load_models=broken_loader, now=lambda: current[0])
        self.assertEqual(result["status"], "infra_unknown")
        self.assertEqual(result["failure"]["phase"], "model_loading")
        self.assertEqual(result["cumulative_seconds"], 60.)
        self.assertIsNone(terminal(self.stage, "fixture-0", "utlsa"))

    def test_runtime_real_update_and_snapshot_clock_includes_loading_and_setup(self):
        self.prepare()
        from types import SimpleNamespace
        current, load_count = [0.], [0]
        class CPUObjectives:
            def __init__(self, models, device, tokens, record, clock, **kwargs):
                self.record, self.clock = record, clock
            def setup(self, method, target, pair_id):
                current[0] += 30.
            def loss(self, name, arm, waveform):
                self.clock.check()
                self.record("objective_forward_started", name)
                current[0] += 100.
                value = (waveform - .08).square().mean()
                self.record("objective_forward_completed", name)
                value.register_hook(lambda grad: (self.record("objective_backward_started", name), grad)[1])
                return value
        cpu = SimpleNamespace(**vars(self.b))
        cpu.Objectives = CPUObjectives
        def loader(*args):
            load_count[0] += 1
            current[0] += 20.
            return {}
        result = run_trajectory(self.stage, "fixture-0", "utlsa", self.runtime_job(), cpu,
                                load_models=loader, now=lambda: current[0])
        self.assertEqual(result["status"], "complete")
        self.assertEqual(load_count[0], 1)
        self.assertGreater(result["completed_updates_this_attempt"], 0)
        self.assertGreaterEqual(result["cumulative_seconds"], 350.)
        commits, _, _ = history(self.stage, "fixture-0--utlsa")
        self.assertGreater(len(commits), 0)
        self.assertEqual(result["model_calls_this_attempt"]["objective_forward_started"], result["completed_updates_this_attempt"] * 3)
        self.assertEqual(result["model_calls_this_attempt"]["objective_backward_started"], result["model_calls_this_attempt"]["objective_backward_completed"])

    def test_score_cpu_queries_controls_once_and_preserves_unknown_endpoints(self):
        self.prepare()
        seal(self.stage, seal_unknown=True)
        slots = a.read(self.stage / "generation/score_slots.json")["rows"]
        queries, loads = [], []
        torch = self.b.torch
        class Processor:
            @classmethod
            def from_pretrained(cls, *args, **kwargs):
                return cls()
            def __call__(self, waveform, **kwargs):
                return SimpleNamespace(input_features=torch.tensor(waveform).reshape(1, 1, -1))
            def batch_decode(self, ids, **kwargs):
                return ["synthetic decoded words"]
        class Model:
            config = SimpleNamespace(eos_token_id=5)
            def __init__(self, name):
                self.name = name
            def generate(self, features, **kwargs):
                queries.append(self.name)
                return torch.tensor([[1, 5]])
        def loader(names, device, output):
            loads.extend(names)
            return {name: Model(name) for name in names}
        cpu = SimpleNamespace(**vars(self.b))
        cpu.helpers = SimpleNamespace(load_models=loader, WhisperProcessor=Processor)
        cpu.MODELS = {name: name for name in MODEL_NAMES}
        def job(suffix):
            output = self.stage / "jobs" / suffix
            output.mkdir(parents=True)
            return {"job_id": str(output), "output": str(output), "device": "cpu",
                    "started_perf_counter": time.perf_counter(), "started_unix": time.time(),
                    "hard_limit_seconds": 100.}
        with patch.object(torch.cuda, "empty_cache", return_value=None):
            rows = a18.score_worker(self.stage, job("cpu-score-first"), cpu, slots=slots)
            a18.score_worker(self.stage, job("cpu-score-resume"), cpu, slots=slots)
        self.assertEqual(len(queries), 40)
        self.assertEqual(loads, list(MODEL_NAMES))
        self.assertEqual(sum(row["status"] == "complete" for row in rows), 40)
        self.assertEqual(sum(row["status"] == "infra_unknown" for row in rows), 160)
        canonical = a.read(recover(self.stage))
        self.assertEqual(canonical["actual_decode_attempts"], 40)
        self.assertEqual(canonical["actual_victim_queries"], 10)
        self.assertEqual(canonical["actual_proxy_decode_queries"], 30)

    def test_cli_verify_seal_and_recover_fresh_cpu_stage(self):
        self.prepare()
        for arguments in (("verify",), ("seal", "--seal-unknown"), ("recover",)):
            completed = subprocess.run(
                [sys.executable, "-B", "-m", "engine", *arguments,
                 "--work-dir", str(self.root), "--run-name", "stage"],
                cwd=HERE.parent, text=True, capture_output=True, timeout=45,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(a.read(self.stage / "scoring/recovery-001.json")["planned_slots"], 200)

    def test_formal_100_slot_counts(self):
        self.stage.mkdir(parents=True)
        pairs, rows = [], []
        for i in range(100):
            pair_id, target_id = f"synthetic-{i}", f"target-{i % 10}"
            pairs.append({"id": pair_id, "target_id": target_id, "speaker_id": str(i // 3),
                          "source_reference": "synthetic source", "target_text": "synthetic target",
                          "source": {"path": f"source-{i}.wav", "sha256": "1" * 64},
                          "target": {"path": target_id + ".wav", "sha256": "2" * 64}})
            for method in METHODS:
                rows.append({"id": pair_id + "--" + method, "pair_id": pair_id, "method": method,
                             "primary_endpoint": True, "endpoint_seconds": 1500., "kind": "endpoint", "status": "infra_unknown"})
        a.write(self.stage / "pairs.json", {"pairs": pairs})
        a.write(self.stage / "config.json", {"scoring_models": ["base", "small", "medium", "large-v3"]})
        slots = make_score_slots(self.stage, rows)
        self.assertEqual(sum(s["kind"] == "endpoint" for s in slots), 2000)
        self.assertEqual(sum(s["kind"] == "clean_source" for s in slots), 400)
        self.assertEqual(sum(s["kind"] == "clean_target" for s in slots), 40)
        self.assertEqual(len({s["slot_id"] for s in slots}), 2440)


class FormalUnknownTests(unittest.TestCase):
    """Scheduling and hardware failures over synthetic full-matrix metadata."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="formal-unknown-fixture-")
        self.root = Path(self.temporary.name)
        self.stage = self.root / "runs/stage"
        pairs = [{"id": f"pair-{i:03d}", "pair_id": f"pair-{i:03d}", "target_id": f"target-{i % 10}",
                  "speaker_id": str(i), "source_reference": "synthetic source", "target_text": "synthetic target",
                  "source": {"path": f"source-{i}.wav", "sha256": "1" * 64},
                  "target": {"path": f"target-{i % 10}.wav", "sha256": "2" * 64}}
                 for i in range(100)]
        self.cfg = configuration({"expected_pairs": 100, "expected_targets": 10}, pairs)
        a.write(self.stage / "config.json", self.cfg)
        a.write(self.stage / "pairs.json", {"pairs": pairs})
        a.write(self.stage / "input_seal.json", {"fixture_only": True, "environment": {}})
        a.write(self.stage / "frozen_manifest.json", {"expected_candidate_slots": 2000,
                "expected_clean_source_slots": 400, "expected_clean_target_slots": 40})
        self.release = self.root / "fixture-release.json"
        a.write(self.release, {"fixture_only": True})

    def tearDown(self):
        self.temporary.cleanup()

    def job(self, label, seconds=None, *, closed=True, mode="generate", branch=None):
        branch = branch or self.cfg["branches"][0]
        output = self.stage / "jobs" / label
        job = {"job_id": str(output), "stage": str(self.stage), "output": str(output),
               "mode": mode, "branch": branch["id"] if mode == "generate" else None,
               "pair_id": branch["pair_id"], "method": branch["method"], "device": branch["device"],
               "guard_pid": 999999999, "guard_process_token": {"start_ticks": "0"},
               "previous_charged_seconds": 0., "hard_limit_seconds": 1500.,
               "started_perf_counter": time.perf_counter(), "started_unix": time.time(),
               "release_path": str(self.release), "release_sha256": a.digest(self.release),
               "input_seal_sha256": a.digest(self.stage / "input_seal.json")}
        a.write(output / "job.json", job)
        if seconds is not None:
            a.write(output / "internal_cost.json", {"job_id": job["job_id"], "conservative_process_seconds": seconds})
            if closed:
                a.write(output / "external_time.json", {"job_id": job["job_id"],
                        "conservative_process_seconds": seconds, "status": "worker_failed"})
        return job

    def attempt(self, job, *, index=1, status="infra_unknown", previous=0.):
        attempt = self.stage / "generation/trajectories" / job["branch"] / "attempts" / f"attempt-{index:03d}"
        a.write(attempt / "started.json", {"job_id": job["job_id"], "job_output": job["output"],
                                          "previous_charged_seconds": previous})
        a.write(attempt / "result.json", {"status": status, "reason": "synthetic_model_IO_failure"})
        return attempt

    def launch_next(self):
        from . import runner, guard
        with patch.object(runner, "verify"), patch.object(runner, "allocation", return_value={}), \
                patch.object(guard, "create_job", return_value={}), \
                patch.object(guard, "run", return_value=(self.stage / "jobs/mock", 0)), patch("builtins.print"):
            return runner.launch(self.stage, self.release, "generate", "pair-000", "rge", "cuda:0")

    def test_formal_exhausted_unknown_advances_and_keeps_full_denominator(self):
        first = self.job("first", 810.)
        self.attempt(first)
        second = self.job("second", 689.5)
        self.attempt(second, index=2, previous=810.)
        self.assertTrue(exhausted_unknown(self.stage, "pair-000", "utlsa"))
        self.assertIsNone(terminal(self.stage, "pair-000", "utlsa"))
        self.assertEqual(self.launch_next(), 0)
        sealed = seal(self.stage, seal_unknown=True)
        canonical = a.read(recover(self.stage))
        self.assertEqual(a.read(sealed)["planned_outcomes"], 500)
        self.assertEqual(canonical["planned_slots"], 2440)
        result = canonical["trajectory_results"][0]
        self.assertEqual(result["status"], "infra_unknown")
        self.assertEqual(result["remaining_trajectory_seconds"], .5)
        self.assertEqual(result["reason"], "remaining_below_engine_minimum_allocation")
        self.assertEqual(result["infrastructure_reason"], "synthetic_model_IO_failure")
        self.assertEqual(sum(row["kind"] == "endpoint" for row in canonical["rows"]), 2000)

    def test_allocatable_remainder_and_calibration_do_not_advance(self):
        job = self.job("partial", 1498.)
        self.attempt(job)
        self.assertFalse(exhausted_unknown(self.stage, "pair-000", "utlsa"))
        with self.assertRaisesRegex(ValueError, "rotating within-pair"):
            self.launch_next()
        for name in ("internal_cost.json", "external_time.json"):
            path = Path(job["output"]) / name
            value = a.read(path)
            value["conservative_process_seconds"] = 1500.
            path.write_text(json.dumps(value))
        self.cfg["expected_pairs"] = 6
        (self.stage / "config.json").write_text(json.dumps(self.cfg))
        self.assertFalse(exhausted_unknown(self.stage, "pair-000", "utlsa"))
        with self.assertRaisesRegex(ValueError, "rotating within-pair"):
            self.launch_next()

    def test_only_closed_branch_can_advance_while_another_device_is_active(self):
        job = self.job("unclosed", 1500., closed=False)
        self.attempt(job)
        self.assertFalse(exhausted_unknown(self.stage, "pair-000", "utlsa"))
        a.write(Path(job["output"]) / "external_time.json", {"job_id": job["job_id"],
                "conservative_process_seconds": 1500., "status": "worker_failed"})
        job["guard_pid"], job["guard_process_token"] = os.getpid(), process_token(os.getpid())
        (Path(job["output"]) / "job.json").write_text(json.dumps(job))
        self.assertFalse(exhausted_unknown(self.stage, "pair-000", "utlsa"))
        job["guard_pid"] = 999999999
        (Path(job["output"]) / "job.json").write_text(json.dumps(job))
        self.job("other-device", 100., closed=False, branch=self.cfg["branches"][5])
        self.assertTrue(exhausted_unknown(self.stage, "pair-000", "utlsa"))
        self.assertEqual(self.launch_next(), 0)

    def test_worker_hardware_failure_invalidates_complete_even_after_cap_recovery(self):
        from . import runner
        job = self.job("after-work")
        attempt = None
        def completed_work(*args):
            nonlocal attempt
            attempt = self.attempt(job, status="complete")
            return {"status": "complete"}
        grant = {"device": job["device"], "hard_limit_seconds": 1500., "previous_charged_seconds": 0.}
        with patch.object(runner, "verify"), patch.object(runner, "allocation", return_value=grant), \
                patch.object(runner, "backend_for", return_value=SimpleNamespace()), \
                patch.object(a18, "current_environment", return_value={}), patch.object(a18, "configure_gpu"), \
                patch.object(runner, "run_trajectory", side_effect=completed_work), \
                patch.object(runner, "hardware", side_effect=[None, RuntimeError("registered power changed")]):
            code = runner.worker(Path(job["output"]) / "job.json")
        self.assertEqual(code, 1)
        self.assertEqual(a.read(Path(job["output"]) / "internal_cost.json")["status"], "infra_unknown")
        self.assertTrue(a.read(Path(job["output"]) / "worker_failure.json")["post_work_hardware_check_failed"])
        raw = (attempt / "result.json").read_bytes()
        self.assertEqual(a.read(attempt / "result.json")["status"], "complete")
        self.assertIsNone(terminal(self.stage, "pair-000", "utlsa"))
        a.write(Path(job["output"]) / "external_time.json", {"job_id": job["job_id"],
                "conservative_process_seconds": 1500., "status": "external_hard_limit"})
        canonical = a.read(recover(self.stage))
        result = canonical["trajectory_results"][0]
        self.assertEqual(result["status"], "infra_unknown")
        self.assertEqual(result["reason"], a18.HARDWARE_VALIDATION_FAILURE_REASON)
        self.assertEqual(result["remaining_trajectory_seconds"], 0.)
        self.assertTrue(result["post_work_hardware_check_failed"])
        self.assertEqual((attempt / "result.json").read_bytes(), raw)

    def test_score_hardware_failure_preserves_raw_rows_and_allows_budgeted_retry(self):
        seal(self.stage, seal_unknown=True)
        slot = next(row for row in a.read(self.stage / "generation/score_slots.json")["rows"]
                    if row["kind"] == "clean_source" and row["model"] == "base")
        job = self.job("score-after-work", .2, mode="score")
        failure = {"job_id": job["job_id"], "phase": "after_work_hardware",
                   "status": "infra_unknown", "post_work_hardware_check_failed": True}
        a.write(Path(job["output"]) / "worker_failure.json", failure)
        row = {**slot, "status": "complete", "job_id": job["job_id"], "text": "diagnostic text",
               "token_ids": [1, 5], "target_metrics": {"word_exact": True}, "primary_hit": True,
               "decode_attempted": True, "victim_queries": 0, "proxy_decode_queries": 1}
        attempt = self.stage / "scoring/attempts/score-after-work"
        a.append(attempt / "rows.jsonl", row)
        a.append(attempt / "query_starts.jsonl", {"slot_id": slot["slot_id"], "victim_queries": 0,
                                                 "proxy_decode_queries": 1})
        raw = (attempt / "rows.jsonl").read_bytes()
        rows, _ = a18.score_attempt_rows(self.stage)
        self.assertEqual(rows[0]["status"], "infra_unknown")
        self.assertEqual(rows[0]["token_ids"], [1, 5])
        self.assertEqual(rows[0]["text"], "diagnostic text")
        self.assertIsNone(rows[0]["primary_hit"])
        canonical = a.read(recover(self.stage))
        result = next(r for r in canonical["rows"] if r["slot_id"] == slot["slot_id"])
        self.assertEqual(result["status"], "infra_unknown")
        self.assertEqual(canonical["actual_decode_attempts"], 1)
        calls = []
        def unavailable_loader(names, *args):
            calls.extend(names)
            raise OSError("synthetic retry model unavailable")
        cpu = SimpleNamespace(helpers=SimpleNamespace(load_models=unavailable_loader),
                              torch=SimpleNamespace(cuda=SimpleNamespace(empty_cache=lambda: None)))
        a18.score_worker(self.stage, self.job("score-retry", mode="score"), cpu, slots=[slot])
        self.assertEqual(calls, ["base"])
        self.assertEqual((attempt / "rows.jsonl").read_bytes(), raw)


class ModelIdentityTests(unittest.TestCase):
    """Synthetic bytes exercise model-cache registration without loading models."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="model-identity-fixture-")
        self.root = Path(self.temporary.name)
        self.models, expected = {}, {}
        for name in MODEL_NAMES:
            path = self.root / name
            path.mkdir()
            (path / "config.json").write_text('{"model_type":"whisper"}\n')
            (path / "vocab.txt").write_text("CPU synthetic metadata\n")
            blob = self.root / (name + "-blob")
            blob.write_bytes(("synthetic weight " + name).encode())
            (path / "model.safetensors").symlink_to(blob)
            (path / ".cache/huggingface").mkdir(parents=True)
            (path / ".cache/huggingface/metadata.json").write_text("{}")
            (path / "pytorch_model.bin").write_bytes(b"unused alternate format")
            self.models[name] = path
            expected[name] = {filename: a.digest(path / filename)
                              for filename in ("config.json", "vocab.txt", "model.safetensors")}
        self.backend = SimpleNamespace(MODELS=self.models)
        self.expected = self.root / "models.expected.json"
        a.write(self.expected, {"schema": 1, "models": expected})

    def tearDown(self):
        self.temporary.cleanup()

    def test_full_prepare_then_fast_same_host_verification_with_hf_symlinks(self):
        identity = model_identity(self.backend, self.expected)
        self.assertEqual(identity["model_file_count"], 12)
        self.assertEqual(set(identity["model_paths"]), set(MODEL_NAMES))
        real_digest = a.digest
        checked = []
        def metadata_only(path):
            self.assertNotEqual(Path(path).suffix, ".safetensors", "verify rehashed a large weight")
            checked.append(Path(path).name)
            return real_digest(path)
        with patch.object(a, "digest", side_effect=metadata_only):
            _verify_model_identity(self.backend, identity)
        self.assertEqual(checked.count("config.json"), 4)
        self.assertEqual(checked.count("vocab.txt"), 4)
        self.assertEqual(identity["models"]["base"]["model.safetensors"]["sha256"],
                         real_digest(self.models["base"] / "model.safetensors"))

    def test_missing_metadata_and_extra_runtime_dependencies_are_explicit(self):
        (self.models["base"] / "config.json").unlink()
        with self.assertRaisesRegex(FileNotFoundError, "base: config.json.*download_models"):
            model_identity(self.backend, self.expected)
        (self.models["base"] / "config.json").write_text('{"model_type":"whisper"}\n')
        (self.models["base"] / "unexpected.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "unregistered runtime.*unexpected.json"):
            model_identity(self.backend, self.expected)

    def test_weight_change_and_small_file_change_require_new_prepare(self):
        identity = model_identity(self.backend, self.expected)
        (self.models["base"] / "model.safetensors").write_bytes(b"changed synthetic weight")
        with self.assertRaisesRegex(ValueError, "weight fingerprint changed"):
            _verify_model_identity(self.backend, identity)
        (self.models["base"] / "model.safetensors").write_bytes(b"synthetic weight base")
        identity = model_identity(self.backend, self.expected)
        (self.models["small"] / "config.json").write_text('{"model_type":"modified"}')
        with self.assertRaisesRegex(ValueError, "metadata SHA mismatch"):
            _verify_model_identity(self.backend, identity)

    def test_registered_expected_document_cannot_disappear(self):
        identity = model_identity(self.backend, self.expected)
        self.expected.unlink()
        with self.assertRaisesRegex(FileNotFoundError, "registered model SHA file"):
            _verify_model_identity(self.backend, identity)


class HardwareProbeTests(unittest.TestCase):
    def test_observed_power_and_visible_device_routing_are_registered(self):
        raw = ("2, GPU-two, NVIDIA GeForce RTX 3090, 275.5, 24576, 0, 0\n"
               "5, GPU-five, NVIDIA GeForce RTX 3090, 310.0, 24576, 0, 0\n")
        with patch.dict(os.environ, {"CUDA_VISIBLE_DEVICES": "5,2"}), patch.object(a18, "_smi", return_value=raw):
            first, second = a18.probe_device("cuda:0"), a18.probe_device("cuda:1")
        self.assertEqual(first["uuid"], "GPU-five")
        self.assertEqual(first["power_limit_watts"], 310.)
        self.assertEqual(second["uuid"], "GPU-two")
        self.assertEqual(second["power_limit_watts"], 275.5)

    def test_missing_smi_does_not_invent_power_and_busy_gpu_is_rejected(self):
        with patch.object(a18, "_smi", side_effect=FileNotFoundError("no GPU in CPU fixture")):
            result = a18.probe_device("cuda:0")
        self.assertIsNone(result["power_limit_watts"])
        self.assertTrue(result["probe_error"])
        probe = fake_probe("cuda:0")
        with tempfile.TemporaryDirectory() as output, patch.object(a18, "probe_device", return_value=probe), \
                patch.object(a18, "_smi", return_value="123, fixture-cuda0, 256\n"):
            with self.assertRaisesRegex(RuntimeError, "compute process"):
                a18.hardware_snapshot(Path(output), "cuda:0", "before_cuda",
                                      {"device_probes": {"cuda:0": probe}, "gpu_name": probe["name"]})


if __name__ == "__main__":
    unittest.main(verbosity=2)
