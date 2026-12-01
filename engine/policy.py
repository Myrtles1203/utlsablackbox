"""Read-only release validation and conservative accounting; imports no CUDA."""
from __future__ import annotations

from contextlib import contextmanager
import fcntl
import math
import os
from pathlib import Path

from .shared import ROOT, a, owned, plan, run_root, safe_id

MINIMUM_ALLOCATION_SECONDS = 1.0


def positive(value):
    if not isinstance(value, (int, float)) or isinstance(value, bool) or not math.isfinite(value) or value <= 0:
        raise ValueError("allocation must be finite and positive")
    return float(value)


def process_token(pid):
    try:
        # comm can contain spaces/parentheses: split after its final ')'.
        fields = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
        return {"start_ticks": fields[19], "state": fields[0]}
    except (FileNotFoundError, ProcessLookupError):
        return None


def is_live(pid, token):
    now = process_token(pid)
    return bool(now and now["state"] != "Z" and token and now["start_ticks"] == token["start_ticks"])


def job_cost(directory):
    rows = [a.read(directory / name) for name in ("internal_cost.json", "external_time.json") if (directory / name).exists()]
    if not rows:
        return 0.
    job = a.read(directory / "job.json")
    if any(row["job_id"] != job["job_id"] for row in rows):
        raise ValueError("cost record belongs to a different job")
    return a.reconcile_costs(rows)["process_seconds"]


def costs(stage):
    rows, open_jobs = [], []
    for path in sorted((Path(stage) / "jobs").glob("*/job.json")):
        seconds = job_cost(path.parent)
        rows.append({"job_id": a.read(path)["job_id"], "conservative_process_seconds": seconds})
        if not (path.parent / "external_time.json").exists():
            open_jobs.append(str(path))
    return {**a.reconcile_costs(rows), "open_jobs": open_jobs,
            "parallel_device_times_added": True, "nested_phases_not_added_again": True}


def assert_closed(stage, *, branch_id=None):
    """Never infer a dead watchdog or dead worker merely from a result file."""
    for path in (Path(stage) / "jobs").glob("*/job.json"):
        job = a.read(path)
        if branch_id is not None and (job.get("mode") != "generate" or job.get("branch") != branch_id):
            continue
        if not (path.parent / "external_time.json").exists():
            raise ValueError("every independent guard must close before recovery/sealing")
        if is_live(job["guard_pid"], job["guard_process_token"]):
            raise ValueError("guard process is still alive")
        child_file = path.parent / "child.json"
        if child_file.exists():
            child = a.read(child_file)
            if is_live(child["pid"], child["process_token"]):
                raise ValueError("worker process is still alive")


@contextmanager
def lock(name, *, blocking=False, stage=None):
    # All stages under one work tree share this lock namespace.  Keeping locks
    # outside individual stages prevents two stages from concurrently consuming
    # one of the eight devices or one operator budget.
    if stage is not None:
        stage_path = Path(stage).resolve()
        directory = next((parent for parent in [stage_path, *stage_path.parents]
                          if parent.name == "runs"), run_root()) / ".locks"
    else:
        directory = run_root() / ".locks"
    directory.mkdir(parents=True, exist_ok=True)
    with (directory / (safe_id(name) + ".lock")).open("a") as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | (0 if blocking else fcntl.LOCK_NB))
        yield stream


def bound_document(reference, stage, seal_sha, kind):
    path = Path(reference.get("path", ""))
    if not path.is_absolute() or not path.is_file() or a.digest(path) != reference.get("sha256"):
        raise ValueError(f"{kind} requires an absolute, hash-bound operator reference")
    document = a.read(path)
    if (document.get("schema") != 1 or document.get("approved") is not True
            or document.get("stage") != str(stage) or document.get("input_seal_sha256") != seal_sha):
        raise ValueError(f"{kind} is not approved for this exact stage and input seal")
    return document


def allocation(stage, release, mode, pair_id=None, method=None, *, current_job=None):
    """Call under the shared budget lock when reserving a new process."""
    stage = owned(stage)
    release = Path(release).resolve()
    cfg = a.read(stage / "config.json")
    grant = a.read(release)
    seal_sha = a.digest(stage / "input_seal.json")
    if (grant.get("schema") != 1 or grant.get("owner") != "operator" or grant.get("approved") is not True
            or grant.get("stage") != str(stage) or grant.get("input_seal_sha256") != seal_sha):
        raise ValueError("an explicit operator release bound to this stage and input seal is required")
    preflight = bound_document(grant.get("preflight", {}), stage, seal_sha, "automatic preflight")
    if preflight.get("kind") != "automatic_schema_and_hash_checks":
        raise ValueError("preflight must identify its automatic schema and hash checks")
    auth = bound_document(grant.get("budget_authorization", {}), stage, seal_sha, "budget authorization")
    if auth.get("owner") != "operator":
        raise ValueError("budget authorization must be owned by the operator")
    budget_id = safe_id(auth["budget_id"])
    total = positive(auth["total_budget_gpu_seconds"])
    prior = auth["charged_before_gpu_seconds"]
    if isinstance(prior, bool) or not isinstance(prior, (int, float)) or not math.isfinite(prior) or prior < 0:
        raise ValueError("operator must supply finite historical charges")
    stage_cap, release_cap = positive(auth["max_gpu_seconds"]), positive(grant["max_gpu_seconds"])
    if stage_cap > total - prior or release_cap > stage_cap:
        raise ValueError("release/stage allocation exceeds the operator's remaining total budget")
    modes = grant.get("allowed_modes", {})
    cap_sum = sum(positive(row["hard_limit_seconds"]) for row in modes.values())
    if cap_sum > release_cap:
        raise ValueError("sum of mode allocations exceeds maximum release allocation")
    if mode == "generate":
        branch, _, _ = plan(stage, pair_id, method)
        allowed = grant.get("allowed_branches", [])
        registered = {row["id"] for row in cfg["branches"]}
        if not isinstance(allowed, list) or len(allowed) != len(set(allowed)) or not set(allowed) <= registered or branch["id"] not in allowed:
            raise ValueError("pair/method lacks explicit operator allowed_branches authorization")
        device, cell = branch["device"], branch["id"]
        key = "generate:gpu" + device.split(":")[-1]
        registered_cap = cfg["trajectory_budget_seconds"] * sum(row["device"] == device for row in cfg["branches"])
        cell_cap = cfg["trajectory_budget_seconds"]
    elif mode == "score":
        device, key, cell = cfg["score_device"], "score", None
        registered_cap = cell_cap = cfg["score_hard_limit_seconds"]
    else:
        raise ValueError("invalid released mode")
    mode_grant = modes.get(key)
    if not mode_grant or mode_grant["device"] != device or positive(mode_grant["hard_limit_seconds"]) > registered_cap:
        raise ValueError("release changes the frozen device or exceeds its registered time")
    stage_charged = device_charged = cell_charged = global_charged = 0.
    stage_reserved = global_reserved = 0.
    # Search the shared run tree, including calibration and formal stages.  A
    # stage may be supplied through UTLSA_WORK_DIR, so derive its runs root when
    # possible instead of relying on the package checkout location.
    runs_root = next((parent for parent in [stage, *stage.parents] if parent.name == "runs"), run_root())
    for path in runs_root.rglob("jobs/*/job.json"):
        job = a.read(path)
        if job["job_id"] == current_job:
            continue
        is_stage = Path(job["stage"]) == stage
        if not is_stage and job.get("budget_id") != budget_id:
            continue
        closed = (path.parent / "external_time.json").exists()
        charged = job_cost(path.parent)
        if is_stage:
            stage_charged += charged
            if not closed:
                stage_reserved += max(0., job["hard_limit_seconds"] - charged)
                if job["device"] == device:
                    raise ValueError("a previous guard on this device has not closed")
            if job["mode"] == mode and job["device"] == device:
                device_charged += charged
                if job.get("branch") == cell:
                    cell_charged += charged
        if job.get("budget_id") == budget_id:
            if job["total_budget_gpu_seconds"] != total or job["charged_before_gpu_seconds"] != prior:
                raise ValueError("shared budget identity cannot reset its historical charges or limit")
            global_charged += charged
            if not closed:
                global_reserved += max(0., job["hard_limit_seconds"] - charged)
    remaining = cell_cap - cell_charged
    allowed_remaining = min(mode_grant["hard_limit_seconds"] - device_charged,
                            release_cap - stage_charged - stage_reserved,
                            stage_cap - stage_charged - stage_reserved,
                            total - prior - global_charged - global_reserved)
    # A cell must retain the same registered horizon, even when releases are small.
    if remaining <= MINIMUM_ALLOCATION_SECONDS or allowed_remaining + 1e-7 < remaining:
        raise ValueError("insufficient remaining allocation for the entire registered cell/score horizon")
    return {"device": device, "hard_limit_seconds": remaining, "previous_charged_seconds": cell_charged,
            "budget_id": budget_id, "total_budget_gpu_seconds": total, "charged_before_gpu_seconds": prior,
            "stage_max_gpu_seconds": stage_cap, "release_max_gpu_seconds": release_cap,
            "branch": cell, "mode_key": key}
