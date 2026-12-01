#!/usr/bin/env python3
"""Prepare, run, inspect, and resume the registered eight-GPU experiment.

Only ``run --budget-gpu-hours N --previous-gpu-hours N`` enables GPU commands.
The other commands perform CPU work only. All model calls remain in the engine.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from copy import deepcopy
from datetime import datetime, timezone
import fcntl
import json
import math
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import threading
import time
import uuid

try:
    from . import authorize as auth
except ImportError:
    import authorize as auth

ROOT = Path(__file__).resolve().parents[1]
METHODS = ("utlsa", "rge", "dgwe", "ce_sum", "full_frame")
DEVICES = tuple(f"cuda:{i}" for i in range(8))
ALGORITHM_FAILURES = {"algorithm", "algorithm_failure", "numerical_failure", "numeric_failure",
                      "generation_failed", "no_budget_eligible_candidate"}


class PauseExperiment(RuntimeError):
    """Leave the current immutable stage ready for an explicit same-state run."""


def safe_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", value):
        raise ValueError(f"Unsafe experiment/profile identifier: {value!r}")
    return value


def pair_id(row):
    value = row.get("pair_id", row.get("id"))
    if row.get("id", value) != value or row.get("pair_id", value) != value:
        raise ValueError("Manifest pair identifier aliases disagree")
    return safe_id(value)


def save_state(state):
    auth.write(Path(state["experiment_dir"]) / "experiment.json", state)


@contextmanager
def experiment_lock(directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / ".launcher.lock").open("a") as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise ValueError("Another launcher owns this experiment; inspect it with status") from error
        yield


def load_state(work_dir, experiment_id=None):
    work_dir = Path(work_dir).expanduser().resolve()
    pointer = work_dir / "active_experiment.json"
    if experiment_id is None:
        if not pointer.exists():
            return None
        experiment_id = auth.read(pointer)["experiment_id"]
    path = work_dir / "experiments" / safe_id(experiment_id) / "experiment.json"
    if not path.exists():
        return None
    state = auth.read(path)
    if (state.get("schema") != 1 or state["experiment_id"] != experiment_id
            or state["work_dir"] != str(work_dir) or state["experiment_dir"] != str(path.parent)):
        raise ValueError("Experiment record belongs to a different work directory")
    for entry in state["stages"]:
        if Path(entry["stage_dir"]) != work_dir / "runs" / safe_id(entry["name"]):
            raise ValueError("Stage escapes this experiment's run tree")
    return state


def verify_bindings(state, args=None):
    overrides = {"config": "config", "manifest": "manifest", "protocol": "protocol",
                 "calibration_plan": "calibration_plan", "models_config": "models_config"}
    for name, binding in state["inputs"].items():
        if not Path(binding["path"]).is_file() or auth.digest(binding["path"]) != binding["sha256"]:
            raise ValueError(f"Registered {name} changed or is missing: {binding['path']}")
        if args is not None and name in overrides:
            requested = getattr(args, overrides[name], None)
            if requested is not None and str(Path(requested).expanduser().resolve()) != binding["path"]:
                raise ValueError(f"A resumed experiment cannot change --{name.replace('_', '-')}")
    if args is not None and args.skip_calibration is not None and args.skip_calibration != state["skip_calibration"]:
        raise ValueError("A resumed experiment cannot change its calibration policy")


def experiment_spec(args, *, require_models=True):
    """Build the CPU plan without creating stages or authorizing any work."""
    work_dir = Path(args.work_dir).expanduser().resolve()
    base_path = Path(args.config or ROOT / "configs/config.server8.json").expanduser().resolve()
    base = auth.read(base_path)
    manifest = Path(args.manifest or ROOT / "data/manifest.json").expanduser().resolve()
    protocol = Path(args.protocol or ROOT / "configs/protocol.md").expanduser().resolve()
    plan_path = Path(args.calibration_plan or ROOT / "configs/calibration_plan.json").expanduser().resolve()
    plan = auth.read(plan_path)
    records = auth.read(manifest)["records"]
    old_manifest = (plan_path.parent / plan["source_manifest"]).resolve()
    old_records = auth.read(old_manifest)["records"]
    if (len(records) != 100 or len({pair_id(p) for p in records}) != 100
            or set(base["methods"]) != set(METHODS) or len(base["methods"]) != 5
            or base["epsilon"] != .05 or float(base["trajectory_budget_seconds"]) != 1500.
            or base["devices"] != list(DEVICES)):
        raise ValueError("Formal registration must contain 100 pairs, five methods, epsilon .05, 1500s and eight devices")
    if (len(old_records) != 6 or {pair_id(p) for p in old_records} != set(plan["source_pair_ids"])
            or set(plan["source_pair_ids"]) & {pair_id(p) for p in records}
            or plan["epsilon"] != .05 or float(plan["trajectory_budget_seconds"]) != 600.):
        raise ValueError("Calibration must use exactly the separate six old pairs at .05 and 600s")
    profiles = plan["profiles"]
    if (len(profiles) != 10 or len({safe_id(p["profile_id"]) for p in profiles}) != 10
            or Counter(p["method"] for p in profiles) != Counter({m: 2 for m in METHODS})
            or any(sum(bool(p["incumbent"]) for p in profiles if p["method"] == m) != 1 for m in METHODS)):
        raise ValueError("Calibration requires two registered profiles and one incumbent per method")
    for profile in profiles:
        auth.hours(profile["learning_rate"], "registered learning rate")
    model_arg = args.models_config or os.environ.get("UTLSA_MODEL_CONFIG")
    model_path = Path(model_arg).expanduser().resolve() if model_arg else (ROOT / base.get("model_config", "configs/models.json")).resolve()
    paths = {"config": base_path, "manifest": manifest, "protocol": protocol,
             "calibration_plan": plan_path, "old_manifest": old_manifest}
    if require_models or model_path.is_file():
        if not model_path.is_file():
            raise ValueError("A model configuration is required: pass --models-config or set UTLSA_MODEL_CONFIG")
        models = auth.read(model_path)
        if any(not isinstance(models.get(m), str) or not models[m] for m in ("base", "small", "medium", "large-v3")):
            raise ValueError("Model configuration must map base/small/medium/large-v3 to local paths")
        paths["models_config"] = model_path
    # Reading the registration is useful before model downloads as well.
    bindings = {key: {"path": str(path), "sha256": auth.digest(path)} for key, path in paths.items()}
    identifier = safe_id(args.experiment_id or datetime.now(timezone.utc).strftime("exp-%Y%m%dT%H%M%SZ-") + uuid.uuid4().hex[:8])
    directory = work_dir / "experiments" / identifier
    skip = bool(args.skip_calibration)
    base = deepcopy(base)
    base["model_config"] = str(model_path)
    base["expected_pairs"], base["expected_targets"] = 100, len({p["target_id"] for p in records})
    stages = []
    if not skip:
        for profile in profiles:
            raw = deepcopy(base)
            raw.update(methods=[profile["method"]], expected_pairs=6,
                       expected_targets=len({p["target_id"] for p in old_records}),
                       trajectory_budget_seconds=600., primary_endpoint_seconds=600.,
                       auxiliary_endpoints_seconds=[], update_milestones=[],
                       score_hard_limit_seconds=float(plan.get("score_hard_limit_seconds", 240.)),
                       method_seeds=plan["method_seeds"],
                       calibration_plan_sha256=auth.digest(plan_path),
                       calibration_profile_id=profile["profile_id"],
                       configuration_status="registered_olddev_LR_candidate")
            raw.pop("pair_devices", None)
            raw["learning_rates"][profile["method"]] = profile["learning_rate"]
            name = identifier + "-cal-" + profile["profile_id"]
            stages.append({"name": name, "kind": "calibration", "profile_id": profile["profile_id"],
                           "stage_dir": str(work_dir / "runs" / name), "manifest": str(old_manifest),
                           "config_path": str(directory / "configs" / (name + ".json")),
                           "planned_config": raw, "planned_gpu_seconds": auth.planned_seconds(raw, 6)})
    else:
        base["learning_rates"].update({p["method"]: p["learning_rate"] for p in profiles if p["incumbent"]})
        base.pop("calibration_selection", None)
        base["configuration_status"] = "incumbents_without_new_calibration_not_selected_best"
        base["calibration_skipped"] = True
    name = identifier + "-formal"
    stages.append({"name": name, "kind": "formal", "stage_dir": str(work_dir / "runs" / name),
                   "manifest": str(manifest), "config_path": str(directory / "configs" / (name + ".json")),
                   "planned_config": base, "planned_gpu_seconds": auth.planned_seconds(base, 100)})
    return {"schema": 1, "experiment_id": identifier, "work_dir": str(work_dir),
            "experiment_dir": str(directory), "skip_calibration": skip,
            "inputs": bindings, "models_config": str(model_path), "stages": stages,
            "configuration_status": base.get("configuration_status", "calibration_pending"),
            "new100_model_outputs_used_for_selection": False}


class CommandRunner:
    """Log child commands and stop only processes launched by this instance."""

    def __init__(self, state):
        self.state = state
        self.directory = Path(state["experiment_dir"])
        self.gpu_enabled = False
        self.cancelled = threading.Event()
        self.mutex = threading.Lock()
        self.children = set()

    def event(self, kind, **fields):
        row = {"unix_time": time.time(), "event": kind, **fields}
        with self.mutex:
            self.directory.mkdir(parents=True, exist_ok=True)
            with (self.directory / "progress.jsonl").open("a") as stream:
                stream.write(json.dumps(row, ensure_ascii=False) + "\n")
        print(json.dumps(row, ensure_ascii=False), flush=True)

    def cancel(self):
        self.cancelled.set()
        with self.mutex:
            children = list(self.children)
        for child in children:
            if child.poll() is None:
                try:
                    # The engine guard handles SIGINT, closes its cost record,
                    # and terminates its own worker session.
                    child.send_signal(signal.SIGINT)
                except ProcessLookupError:
                    pass

    def command(self, argv, label, *, gpu=False):
        if gpu and not self.gpu_enabled:
            raise ValueError("GPU commands require the explicit run budget")
        if self.cancelled.is_set():
            raise PauseExperiment("Scheduling stopped; resume this experiment with run")
        logs = self.directory / "logs"
        logs.mkdir(parents=True, exist_ok=True)
        prefix = logs / (str(time.time_ns()) + "-" + safe_id(label))
        env = os.environ.copy()
        env["UTLSA_MODEL_CONFIG"] = self.state["models_config"]
        env["UTLSA_WORK_DIR"] = self.state["work_dir"]
        env["PYTHONPATH"] = str(ROOT) + os.pathsep + env.get("PYTHONPATH", "")
        record = {"argv": list(map(str, argv)), "cwd": str(ROOT), "gpu_command": gpu,
                  "models_config": self.state["models_config"], "started_unix": time.time()}
        auth.write(str(prefix) + ".command.json", record)
        self.event("command_start", label=label, command=record["argv"], log_prefix=str(prefix))
        child = None
        try:
            with Path(str(prefix) + ".stdout.log").open("xb") as stdout, Path(str(prefix) + ".stderr.log").open("xb") as stderr:
                child = subprocess.Popen(record["argv"], cwd=ROOT, env=env, stdout=stdout, stderr=stderr,
                                         start_new_session=True)
                with self.mutex:
                    self.children.add(child)
                cancel_at = None
                while True:
                    if self.cancelled.is_set() and cancel_at is None:
                        cancel_at = time.monotonic()
                        if child.poll() is None:
                            child.send_signal(signal.SIGINT)
                    try:
                        code = child.wait(timeout=.25)
                        break
                    except subprocess.TimeoutExpired:
                        if cancel_at is not None and time.monotonic() - cancel_at > 30:
                            raise PauseExperiment("Own guard has not closed after SIGINT; its open job blocks recovery")
            record["returncode"] = code
            return code
        except BaseException as error:
            record["exception"] = repr(error)
            if child is not None and child.poll() is None and not self.cancelled.is_set():
                self.cancel()
                try:
                    child.wait(timeout=30)
                except subprocess.TimeoutExpired:
                    record["guard_still_running"] = True
            raise
        finally:
            if child is not None and child.poll() is not None:
                with self.mutex:
                    self.children.discard(child)
            record["finished_unix"] = time.time()
            auth.write(str(prefix) + ".command.json", record)
            self.event("command_end", label=label, returncode=record.get("returncode"),
                       exception=record.get("exception"), log_prefix=str(prefix))

    def engine(self, mode, entry, **options):
        argv = [sys.executable, "-B", "-m", "engine", mode, "--stage-dir", entry["stage_dir"],
                "--work-dir", self.state["work_dir"]]
        for name, value in options.items():
            flag = "--" + name.replace("_", "-")
            if isinstance(value, bool):
                if value:
                    argv.append(flag)
            else:
                argv.extend([flag, str(value)])
        code = self.command(argv, mode + "-" + entry["name"], gpu=mode in {"generate", "score"})
        if code and mode not in {"generate", "score"}:
            raise ValueError(f"CPU engine {mode} failed for {entry['stage_dir']}; see command logs")
        return code


def job_rows(stage):
    rows = []
    for path in sorted((Path(stage) / "jobs").glob("*/job.json")):
        job = auth.read(path)
        charges = []
        for name in ("internal_cost.json", "external_time.json"):
            cost_path = path.parent / name
            if cost_path.exists():
                cost = auth.read(cost_path)
                if cost["job_id"] != job["job_id"]:
                    raise ValueError(f"Cost identity mismatch: {cost_path}")
                seconds = cost.get("conservative_process_seconds", cost.get("elapsed_seconds", 0.))
                if not isinstance(seconds, (int, float)) or not math.isfinite(seconds) or seconds < 0:
                    raise ValueError(f"Invalid process charge: {cost_path}")
                charges.append(seconds)
        rows.append({**job, "measured_process_seconds": max(charges, default=0.),
                     "closed": (path.parent / "external_time.json").exists(),
                     "job_path": str(path)})
    return rows


def process_live(pid, token):
    if not pid or not token:
        return False
    try:
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
        return fields[0] != "Z" and fields[19] == token["start_ticks"]
    except (FileNotFoundError, ProcessLookupError):
        return False


def assert_closed(stage):
    for job in job_rows(stage):
        if not job["closed"] or process_live(job.get("guard_pid"), job.get("guard_process_token")):
            raise PauseExperiment(f"Unclosed guard blocks recovery, sealing, and resumption: {job['job_path']}")
        child_path = Path(job["job_path"]).parent / "child.json"
        if child_path.exists():
            child = auth.read(child_path)
            if process_live(child["pid"], child["process_token"]):
                raise PauseExperiment(f"Worker is still alive: {child_path}")


def branch_result(stage, branch):
    starts = sorted((Path(stage) / "generation/trajectories" / branch["id"]).glob("attempts/attempt-*/started.json"))
    if not starts:
        return None
    attempt = starts[-1].parent
    result = auth.read(attempt / "result.json") if (attempt / "result.json").exists() else None
    recovered = attempt / "recovered_interruption.json"
    if recovered.exists():
        recovery = auth.read(recovered)
        if not result or result["status"] == "infra_unknown" or recovery.get("post_work_hardware_check_failed"):
            result = recovery
    started = auth.read(starts[-1])
    hardware_failure = Path(started["job_output"]) / "worker_failure.json"
    if hardware_failure.exists() and auth.read(hardware_failure).get("post_work_hardware_check_failed"):
        result = {**(result or {}), "status": "infra_unknown",
                  "reason": "registered_hardware_validation_failed_after_work",
                  "post_work_hardware_check_failed": True, "hardware_validation_failure": auth.read(hardware_failure)}
    return result


def terminal(stage, branch):
    result = branch_result(stage, branch)
    return result if result and result["status"] in {"complete", "failed"} else None


def latest_canonical(stage):
    paths = list((Path(stage) / "scoring").glob("recovery-*.json"))
    return max(paths, key=lambda p: int(p.stem.split("-")[-1]), default=None)


def scores_complete(stage, canonical=None):
    rows = canonical_rows(stage, canonical)
    return rows is not None and all(
        (r["status"] == "complete" and not r.get("possibly_truncated") and not r.get("truncated"))
        or (r["status"] == "failed" and r.get("failure_category") in ALGORITHM_FAILURES) for r in rows)


def canonical_rows(stage, canonical=None):
    path = canonical or latest_canonical(stage)
    if path is None or not (Path(stage) / "generation/candidate_seal.json").exists():
        return None
    document = auth.read(path)
    rows = document["rows"]
    expected = auth.read(Path(stage) / "generation/score_slots.json")["planned_slots"]
    if len(rows) != expected or len({r["slot_id"] for r in rows}) != expected:
        return None
    return rows


def score_remaining(stage):
    cfg = auth.read(Path(stage) / "config.json")
    spent = sum(j["measured_process_seconds"] for j in job_rows(stage) if j["mode"] == "score")
    return max(0., cfg["score_hard_limit_seconds"] - spent)


def scoring_finished(entry):
    stage = Path(entry["stage_dir"])
    if scores_complete(stage):
        return True
    if entry["kind"] != "formal":
        return False
    rows = canonical_rows(stage)
    if rows is None:
        return False
    slots = auth.read(stage / "generation/score_slots.json")["rows"]
    unavailable_generation = {r["slot_id"] for r in slots if r["status"] == "infra_unknown"}
    # A completed truncated read is immutable and cannot be queried again.
    # Analysis retains it as unknown, with the full registered denominator.
    all_read = all(r["status"] == "complete" or
                   (r["status"] == "failed" and r.get("failure_category") in ALGORITHM_FAILURES)
                   or r["slot_id"] in unavailable_generation
                   for r in rows)
    # The engine will not allocate a remaining horizon of <= one second.
    return all_read or score_remaining(stage) <= 1.


def branch_exhausted(stage, branch, cfg, jobs=None):
    if cfg["expected_pairs"] != 100 or set(cfg["methods"]) != set(METHODS):
        return False
    jobs = job_rows(stage) if jobs is None else jobs
    matching = branch_jobs(branch, jobs)
    return (all(j["closed"] for j in matching)
            and cfg["trajectory_budget_seconds"] - sum(j["measured_process_seconds"] for j in matching) <= 1.)


def branch_jobs(branch, jobs):
    return [j for j in jobs if j["mode"] == "generate" and
            (j.get("branch") == branch["id"] or
             (j.get("pair_id") == branch["pair_id"] and j.get("method") == branch["method"]))]


def log_exhausted_unknown(entry, branch, cfg, runner, jobs):
    charged = sum(j["measured_process_seconds"] for j in branch_jobs(branch, jobs))
    result = branch_result(entry["stage_dir"], branch) or {}
    runner.event("generation_unknown_budget_exhausted", stage=entry["name"], branch=branch["id"],
                 status="infra_unknown", reason=result.get("reason"),
                 charged_seconds=charged, remaining_seconds=cfg["trajectory_budget_seconds"] - charged,
                 scheduling_reason="remaining_below_engine_minimum_allocation")


def queues_for(config):
    queues, pair_devices, identities = defaultdict(list), {}, set()
    branches = sorted(config["branches"], key=lambda b: (b["pair_index"], b["order"]))
    for branch in branches:
        if branch["id"] in identities or branch["device"] not in config["devices"]:
            raise ValueError("Duplicate or unregistered frozen branch")
        identities.add(branch["id"])
        previous = pair_devices.setdefault(branch["pair_id"], branch["device"])
        if previous != branch["device"]:
            raise ValueError("All methods of one pair must share one device")
        queues[branch["device"]].append(branch)
    if len(queues) > 8:
        raise ValueError("At most eight device queues are registered")
    return dict(queues)


def validate_frozen(entry, raw):
    cfg = auth.read(Path(entry["stage_dir"]) / "config.json")
    for key in ("methods", "expected_pairs", "expected_targets", "epsilon", "trajectory_budget_seconds",
                "score_hard_limit_seconds", "devices", "score_device", "model_config"):
        if cfg[key] != raw[key]:
            raise ValueError(f"Prepared stage differs from registered {key}: {entry['stage_dir']}")
    if any(cfg["learning_rates"][m] != raw["learning_rates"][m] for m in cfg["methods"]):
        raise ValueError("Prepared learning rates differ from the frozen selected configuration")
    branches = cfg["branches"]
    if len(branches) != cfg["expected_pairs"] * len(cfg["methods"]):
        raise ValueError("Prepared branch matrix is incomplete")
    queues_for(cfg)
    return cfg


def prepare_stage(state, entry, raw, runner):
    config_path, stage = Path(entry["config_path"]), Path(entry["stage_dir"])
    auth.immutable(config_path, raw)
    if stage.exists():
        if not (stage / "input_seal.json").is_file():
            raise ValueError(f"Existing incomplete stage cannot be overwritten: {stage}")
    else:
        runner.engine("prepare", entry, manifest=entry["manifest"], config=config_path,
                      protocol=state["inputs"]["protocol"]["path"])
    runner.engine("verify", entry)
    validate_frozen(entry, raw)
    entry["input_seal_sha256"] = auth.digest(stage / "input_seal.json")
    save_state(state)


def prepare_cpu(state, runner):
    verify_bindings(state)
    for entry in state["stages"]:
        if entry["kind"] == "calibration" or state["skip_calibration"]:
            prepare_stage(state, entry, entry["planned_config"], runner)
    return state


def remaining_budget(state):
    charged, required = 0., 0.
    budget_id = "budget-" + state["experiment_id"]
    for stage in (Path(state["work_dir"]) / "runs").glob("*"):
        if stage.is_dir():
            charged += sum(j["measured_process_seconds"] for j in job_rows(stage)
                           if j.get("budget_id") == budget_id)
    for entry in state["stages"]:
        stage = Path(entry["stage_dir"])
        if not (stage / "input_seal.json").exists():
            required += entry["planned_gpu_seconds"]
            continue
        cfg, jobs = auth.read(stage / "config.json"), job_rows(stage)
        assert_closed(stage)
        for branch in cfg["branches"]:
            if not terminal(stage, branch):
                spent = sum(j["measured_process_seconds"] for j in jobs if j["mode"] == "generate"
                            and (j.get("branch") == branch["id"] or
                                 (j.get("pair_id") == branch["pair_id"] and j.get("method") == branch["method"])))
                required += max(0., cfg["trajectory_budget_seconds"] - spent)
        if not scoring_finished(entry):
            spent = sum(j["measured_process_seconds"] for j in jobs if j["mode"] == "score")
            required += max(0., cfg["score_hard_limit_seconds"] - spent)
    return charged, required


def generate_stage(entry, release, runner):
    stage = Path(entry["stage_dir"])
    cfg = auth.read(stage / "config.json")
    stopped = threading.Event()
    failures = []
    previous_jobs = job_rows(stage)

    def queue(device, branches):
        for branch in branches:
            if stopped.is_set() or runner.cancelled.is_set():
                return
            result = terminal(stage, branch)
            if result:
                runner.event("generation_skip_terminal", stage=entry["name"], branch=branch["id"], status=result["status"])
                continue
            if branch_exhausted(stage, branch, cfg, previous_jobs):
                log_exhausted_unknown(entry, branch, cfg, runner, previous_jobs)
                continue
            try:
                runner.engine("generate", entry, pair=branch["pair_id"], method=branch["method"],
                              device=device, release=release)
                result = terminal(stage, branch)
                if result is None:
                    current_jobs = job_rows(stage)
                    if branch_exhausted(stage, branch, cfg, current_jobs):
                        log_exhausted_unknown(entry, branch, cfg, runner, current_jobs)
                        continue
                    raise PauseExperiment(f"Infrastructure outcome requires CPU recovery: {branch['id']}")
                runner.event("generation_terminal", stage=entry["name"], branch=branch["id"], status=result["status"])
            except BaseException as error:
                stopped.set()
                runner.cancel()
                failures.append(str(error))
                return

    queues = queues_for(cfg)
    executor = ThreadPoolExecutor(max_workers=8)
    try:
        futures = [executor.submit(queue, device, branches) for device, branches in queues.items()]
        for future in as_completed(futures):
            future.result()
    except KeyboardInterrupt:
        stopped.set()
        runner.cancel()
        raise
    finally:
        executor.shutdown(wait=True)
    assert_closed(stage)
    # All queues are now closed. Recovery is never concurrent with a live job.
    runner.cancelled.clear()
    runner.engine("recover", entry)
    jobs = job_rows(stage)
    if failures or any(not terminal(stage, branch) and not branch_exhausted(stage, branch, cfg, jobs)
                       for branch in cfg["branches"]):
        raise PauseExperiment("; ".join(failures) or "Generation remains unknown; use the same run to resume")


def run_stage(state, entry, budget_path, runner):
    stage = Path(entry["stage_dir"])
    runner.engine("verify", entry)
    assert_closed(stage)
    if scoring_finished(entry):
        entry["canonical_path"] = str(latest_canonical(stage))
        entry["finalization_status"] = ("complete" if scores_complete(stage)
                                         else "formal_finalized_with_unknowns_preserve_full_denominator")
        save_state(state)
        return Path(entry["canonical_path"])
    if job_rows(stage):
        runner.engine("recover", entry)
    release = auth.release_for_stage(state["experiment_dir"], entry, budget_path)
    if not (stage / "generation/candidate_seal.json").exists():
        generate_stage(entry, release, runner)
        cfg = auth.read(stage / "config.json")
        unknown = any(not terminal(stage, branch) for branch in cfg["branches"])
        runner.engine("seal", entry, seal_unknown=unknown)
    assert_closed(stage)
    if not scoring_finished(entry):
        runner.engine("score", entry, device=auth.read(stage / "config.json")["score_device"], release=release)
        assert_closed(stage)
        runner.engine("recover", entry)
    canonical = latest_canonical(stage)
    entry["canonical_path"] = str(canonical) if canonical else None
    save_state(state)
    if not scoring_finished(entry):
        raise PauseExperiment(f"Scoring remains incomplete; preserved canonical: {canonical}. Resume this same experiment")
    entry["finalization_status"] = ("complete" if scores_complete(stage, canonical)
                                     else "formal_finalized_with_unknowns_preserve_full_denominator")
    save_state(state)
    runner.event("stage_complete", stage=entry["name"], canonical_path=str(canonical),
                 counts=auth.read(canonical)["counts"])
    return canonical


def selected_formal_config(state, runner):
    formal = next(s for s in state["stages"] if s["kind"] == "formal")
    if state["skip_calibration"]:
        return formal["planned_config"]
    index = {"schema": 1, "profiles": [{"profile_id": s["profile_id"], "stage_dir": s["stage_dir"],
               "canonical_path": s["canonical_path"]} for s in state["stages"] if s["kind"] == "calibration"]}
    directory = Path(state["experiment_dir"])
    index_path = auth.immutable(directory / "calibration-index.json", index)
    selection_dir = directory / "selection"
    if not selection_dir.exists():
        code = runner.command([sys.executable, "-B", str(ROOT / "scripts/select_configuration.py"),
                               "--plan", state["inputs"]["calibration_plan"]["path"], "--index", str(index_path),
                               "--base-config", state["inputs"]["config"]["path"], "--out", str(selection_dir)],
                              "select-configuration")
        if code:
            raise ValueError("Calibration selection failed; see command logs")
    selected = selection_dir / "config.selected.json"
    if state.get("selected_config") and auth.digest(selected) != state["selected_config"]["sha256"]:
        raise ValueError("The frozen selected configuration changed")
    evidence = auth.read(selection_dir / "selection.json")
    if (evidence["plan_sha256"] != state["inputs"]["calibration_plan"]["sha256"]
            or evidence["index_sha256"] != auth.digest(index_path)
            or evidence["new100_model_outputs_used"] is not False):
        raise ValueError("Selection output does not bind the actual old calibration stages")
    raw = auth.read(selected)
    raw["model_config"] = state["models_config"]
    state["selected_config"] = {"path": str(selected), "sha256": auth.digest(selected)}
    state["configuration_status"] = raw["configuration_status"]
    save_state(state)
    return raw


def run_experiment(state, runner, new_hours, previous_hours):
    if new_hours is None or previous_hours is None:
        raise ValueError("run requires explicit --budget-gpu-hours and --previous-gpu-hours")
    # Recover only closed, unfinished stages before computing remaining work.
    for entry in state["stages"]:
        if (Path(entry["stage_dir"]) / "input_seal.json").exists():
            assert_closed(entry["stage_dir"])
            if job_rows(entry["stage_dir"]) and not scoring_finished(entry):
                runner.engine("recover", entry)
    charged, required = remaining_budget(state)
    budget = auth.operator_budget(state["experiment_dir"], state["experiment_id"],
                                 {s["name"]: s["planned_gpu_seconds"] for s in state["stages"]},
                                 new_hours, previous_hours, charged_seconds=charged, required_seconds=required)
    runner.event("operator_budget", new_gpu_hours=new_hours, historical_gpu_hours=previous_hours,
                 already_charged_gpu_hours=charged / 3600., remaining_registered_gpu_hours=required / 3600.,
                 budget_id=auth.read(budget)["budget_id"])
    runner.gpu_enabled = True
    try:
        for entry in state["stages"]:
            if entry["kind"] == "calibration":
                run_stage(state, entry, budget, runner)
        formal = next(s for s in state["stages"] if s["kind"] == "formal")
        raw = selected_formal_config(state, runner)
        prepare_stage(state, formal, raw, runner)
        canonical = run_stage(state, formal, budget, runner)
        output = Path(state["experiment_dir"]) / "analysis"
        if not (output / "analysis.json").exists():
            if output.exists():
                raise ValueError(f"Existing incomplete analysis is preserved: {output}")
            code = runner.command([sys.executable, "-B", str(ROOT / "analysis/analyse.py"),
                                   "--manifest", state["inputs"]["manifest"]["path"],
                                   "--rows", str(canonical), "--out", str(output)], "analyse-formal")
            if code:
                raise ValueError("Formal analysis failed; raw canonical is preserved")
        state["analysis_dir"] = str(output)
        state["complete"] = True
        save_state(state)
    except KeyboardInterrupt as error:
        runner.cancel()
        raise PauseExperiment("Interrupted; own children were signalled. Keep the same experiment to resume") from error
    finally:
        runner.gpu_enabled = False
    return status(state)


def status(state):
    stages = []
    for entry in state["stages"]:
        stage = Path(entry["stage_dir"])
        jobs = job_rows(stage)
        item = {"name": entry["name"], "kind": entry["kind"], "stage_dir": str(stage),
                "prepared": (stage / "input_seal.json").exists(), "actual_jobs": len(jobs),
                "open_jobs": [j["job_path"] for j in jobs if not j["closed"]],
                "charged_gpu_hours": sum(j["measured_process_seconds"] for j in jobs) / 3600.,
                "generation_counts": {}, "canonical_path": None, "scoring_counts": None}
        if item["prepared"]:
            cfg = auth.read(stage / "config.json")
            item["generation_counts"] = dict(Counter((branch_result(stage, b) or {"status": "not_started"})["status"]
                                                     for b in cfg["branches"]))
            item["planned_generation_cells"] = len(cfg["branches"])
        canonical = latest_canonical(stage)
        if canonical:
            document = auth.read(canonical)
            item.update(canonical_path=str(canonical), scoring_counts=document["counts"],
                        actual_decode_attempts=document.get("actual_decode_attempts"),
                        actual_victim_queries=document.get("actual_victim_queries"),
                        scores_complete=scores_complete(stage, canonical),
                        scoring_finalized=scoring_finished(entry),
                        finalization_status=entry.get("finalization_status"))
        stages.append(item)
    budget_path = Path(state["experiment_dir"]) / "operator-budget.json"
    budget = auth.read(budget_path) if budget_path.exists() else None
    return {"experiment_id": state["experiment_id"], "experiment_dir": state["experiment_dir"],
            "complete": state.get("complete", False), "configuration_status": state["configuration_status"],
            "budget": budget, "charged_new_gpu_hours": sum(s["charged_gpu_hours"] for s in stages),
            "stages": stages, "analysis_dir": state.get("analysis_dir")}


def describe_plan(state):
    return {"cpu_only": True, "experiment_id": state["experiment_id"],
            "skip_calibration": state["skip_calibration"],
            "configuration_status": state["configuration_status"],
            "required_new_gpu_hours_at_registered_caps": sum(s["planned_gpu_seconds"] for s in state["stages"]) / 3600.,
            "historical_gpu_hours_are_additional": True, "parallel_device_times_added": True,
            "stages": [{"stage_dir": s["stage_dir"], "kind": s["kind"],
                        "generation_cells": s["planned_config"]["expected_pairs"] * len(s["planned_config"]["methods"]),
                        "registered_gpu_hours": s["planned_gpu_seconds"] / 3600.,
                        "score_device": s["planned_config"]["score_device"],
                        "devices": s["planned_config"]["devices"]} for s in state["stages"]],
            "formal_preparation": "after old calibration selection" if not state["skip_calibration"] else "registered incumbents"}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("prepare", "run", "status", "dry-run"))
    parser.add_argument("--work-dir", required=True, type=Path)
    parser.add_argument("--experiment-id")
    parser.add_argument("--models-config", type=Path)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--protocol", type=Path)
    parser.add_argument("--calibration-plan", type=Path)
    parser.add_argument("--skip-calibration", action="store_true", default=None,
                        help="explicitly use registered incumbents; no selected-best claim")
    parser.add_argument("--budget-gpu-hours", type=float, help="explicit NEW phase envelope, excluding history")
    parser.add_argument("--previous-gpu-hours", type=float, help="historical charges, e.g. 28.51")
    args = parser.parse_args(argv)
    runner, state = None, None
    try:
        state = load_state(args.work_dir, args.experiment_id)
        if args.command == "status":
            if state is None:
                raise ValueError("No experiment exists in this work directory")
            print(json.dumps(status(state), indent=2, ensure_ascii=False))
            return 0
        if state is None:
            state = experiment_spec(args, require_models=args.command != "dry-run")
        else:
            verify_bindings(state, args)
        if args.command == "dry-run":
            print(json.dumps(describe_plan(state), indent=2, ensure_ascii=False))
            return 0
        if args.command == "run":
            if args.budget_gpu_hours is None or args.previous_gpu_hours is None:
                raise ValueError("run requires explicit --budget-gpu-hours and --previous-gpu-hours")
            auth.hours(args.budget_gpu_hours, "--budget-gpu-hours")
            auth.hours(args.previous_gpu_hours, "--previous-gpu-hours", zero=True)
        with experiment_lock(state["experiment_dir"]):
            # Re-read under the lock in case a preceding invocation just exited.
            current = load_state(state["work_dir"], state["experiment_id"])
            if current is not None:
                state = current
                verify_bindings(state, args)
            save_state(state)
            auth.write(Path(state["work_dir"]) / "active_experiment.json", {"experiment_id": state["experiment_id"]})
            runner = CommandRunner(state)
            if args.command == "run":
                charged, required = remaining_budget(state)
                if args.budget_gpu_hours * 3600. + 1e-6 < charged + required:
                    # Reuse the detailed refusal without writing an approval.
                    auth.operator_budget(state["experiment_dir"], state["experiment_id"],
                                         {s["name"]: s["planned_gpu_seconds"] for s in state["stages"]},
                                         args.budget_gpu_hours, args.previous_gpu_hours,
                                         charged_seconds=charged, required_seconds=required)
            prepare_cpu(state, runner)
            output = (run_experiment(state, runner, args.budget_gpu_hours, args.previous_gpu_hours)
                      if args.command == "run" else describe_plan(state))
            print(json.dumps(output, indent=2, ensure_ascii=False))
        return 0
    except (ValueError, KeyError, FileNotFoundError, PauseExperiment, KeyboardInterrupt) as error:
        if runner:
            runner.cancel()
        report = {"status": "paused" if isinstance(error, (PauseExperiment, KeyboardInterrupt)) else "error",
                  "error": str(error)}
        if state is not None:
            report.update(experiment_id=state["experiment_id"], experiment_dir=state["experiment_dir"],
                          resume="Use run with the same --work-dir, --experiment-id, and explicit budget/history")
        print(json.dumps(report, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
