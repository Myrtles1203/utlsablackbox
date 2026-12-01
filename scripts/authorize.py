"""Operator budget records and hash-bound releases, written only by ``run``.

This module imports no model or CUDA code. The launcher calls it only after an
operator supplies both the new GPU-hour envelope and the historical charges.
There are deliberately no checked-in approvals or implicit budget defaults.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import uuid


def read(path):
    return json.loads(Path(path).read_text())


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    """Replace a small launcher record atomically, never a model artifact."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    try:
        with temporary.open("x") as stream:
            json.dump(value, stream, indent=2, ensure_ascii=False, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def immutable(path, value):
    path = Path(path)
    if path.exists():
        if read(path) != value:
            raise ValueError(f"Existing authorization differs; its budget/history cannot reset: {path}")
    else:
        write(path, value)
    return path


def hours(value, name, *, zero=False):
    if (isinstance(value, bool) or not isinstance(value, (int, float))
            or not math.isfinite(value) or value < 0 or (value == 0 and not zero)):
        raise ValueError(f"{name} must be finite and {'nonnegative' if zero else 'positive'}")
    return float(value) * 3600.


def mode_allocations(config):
    """Keep the engine's registered per-device and scoring horizons intact."""
    modes = {}
    for branch in config["branches"]:
        device = branch["device"]
        key = "generate:gpu" + device.split(":")[-1]
        row = modes.setdefault(key, {"device": device, "hard_limit_seconds": 0.})
        row["hard_limit_seconds"] += config["trajectory_budget_seconds"]
    modes["score"] = {"device": config["score_device"],
                      "hard_limit_seconds": config["score_hard_limit_seconds"]}
    return modes


def planned_seconds(config, pair_count):
    return (float(config["trajectory_budget_seconds"]) * pair_count * len(config["methods"])
            + float(config["score_hard_limit_seconds"]))


def operator_budget(experiment_dir, experiment_id, stage_caps, new_hours, previous_hours,
                    *, charged_seconds=0., required_seconds=None):
    """Persist one immutable identity across every calibration/formal stage.

    ``new_hours`` is the new phase envelope; historical consumption is added to
    the cumulative engine limit, and is also recorded as already charged.
    ``required_seconds`` describes unfinished registered work on a resume.
    """
    new_seconds = hours(new_hours, "--budget-gpu-hours")
    prior = hours(previous_hours, "--previous-gpu-hours", zero=True)
    if not stage_caps or any(not math.isfinite(v) or v <= 0 for v in stage_caps.values()):
        raise ValueError("Every planned stage needs a finite positive allocation")
    planned = sum(stage_caps.values())
    required = planned if required_seconds is None else required_seconds
    if (not math.isfinite(charged_seconds) or charged_seconds < 0
            or not math.isfinite(required) or required < 0):
        raise ValueError("Invalid measured cost or remaining registered work")
    if new_seconds + 1e-6 < charged_seconds + required:
        raise ValueError(
            f"Budget refused before GPU launch: this phase needs at least "
            f"{(charged_seconds + required) / 3600.:.6f} GPU hours "
            f"({charged_seconds / 3600.:.6f} already charged + "
            f"{required / 3600.:.6f} remaining); provided {new_hours:g}. "
            f"Historical {previous_hours:g} GPU hours are additional. "
            "Concurrent device times are added, never divided by eight.")
    # Extra operator allowance stays within the same shared budget identity.
    # Distributing it also leaves stage-level room for charged startup/overruns.
    # The frozen per-mode/cell limits are not increased.
    scale = max(1., new_seconds / planned)
    value = {"schema": 1, "owner": "operator", "approved": True,
             "kind": "explicit_operator_gpu_budget", "budget_id": "budget-" + experiment_id,
             "new_budget_gpu_seconds": new_seconds,
             "total_budget_gpu_seconds": prior + new_seconds,
             "charged_before_gpu_seconds": prior,
             "stage_allocations_gpu_seconds": {name: cap * scale for name, cap in stage_caps.items()},
             "registered_matrix_gpu_seconds": planned,
             "authorization_source": "launch_experiment.py run with explicit GPU-hour arguments",
             "parallel_device_times_added": True}
    return immutable(Path(experiment_dir) / "operator-budget.json", value)


def release_for_stage(experiment_dir, stage_entry, budget_path):
    """Bind an already verified stage to the explicit operator budget."""
    stage = Path(stage_entry["stage_dir"]).resolve()
    config = read(stage / "config.json")
    budget = read(budget_path)
    cap = budget["stage_allocations_gpu_seconds"][stage_entry["name"]]
    binding = {"schema": 1, "approved": True, "stage": str(stage),
               "input_seal_sha256": digest(stage / "input_seal.json")}
    output = Path(experiment_dir) / "authorization" / stage_entry["name"]
    preflight = immutable(output / "preflight.json", {
        **binding, "kind": "automatic_schema_and_hash_checks",
        "checks": "engine verify and launcher registered matrix validation",
        "independent_human_review": False})
    auth = immutable(output / "budget.json", {
        **binding, "owner": "operator", "budget_id": budget["budget_id"],
        "total_budget_gpu_seconds": budget["total_budget_gpu_seconds"],
        "charged_before_gpu_seconds": budget["charged_before_gpu_seconds"],
        "max_gpu_seconds": cap,
        "operator_budget": {"path": str(Path(budget_path).resolve()), "sha256": digest(budget_path)}})
    return immutable(output / "release.json", {
        **binding, "owner": "operator", "max_gpu_seconds": cap,
        "allowed_branches": [row["id"] for row in config["branches"]],
        "allowed_modes": mode_allocations(config),
        "preflight": {"path": str(preflight.resolve()), "sha256": digest(preflight)},
        "budget_authorization": {"path": str(auth.resolve()), "sha256": digest(auth)}})
