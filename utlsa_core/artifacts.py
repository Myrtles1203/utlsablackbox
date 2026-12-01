"""Local durable artifacts, deadline clocks, and conservative job accounting.

The checkpoint and ledger protocol is retained from the archived runner.  This
module depends only on the standard library and never initializes CUDA.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import time


def digest(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for block in iter(lambda: stream.read(4 * 1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def fsync_directory(path):
    descriptor = os.open(path, os.O_RDONLY | os.O_DIRECTORY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def write(path, value):
    """Publish once, durably, without replacing an existing artifact."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()
    temporary = path.with_name(path.name + f".partial-{os.getpid()}")
    with temporary.open("xb") as stream:
        stream.write(payload)
        stream.flush()
        os.fsync(stream.fileno())
    # link() is an atomic no-clobber publish, including when two processes race.
    try:
        os.link(temporary, path)
    finally:
        temporary.unlink()
    fsync_directory(path.parent)


def append(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = (json.dumps(value, ensure_ascii=False, allow_nan=False) + "\n").encode()
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o644)
    try:
        offset = 0
        while offset < len(payload):
            offset += os.write(descriptor, payload[offset:])
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def ledger(path):
    """Read complete rows; preserve and disclose a torn final row, never truncate."""
    path = Path(path)
    if not path.exists():
        return [], None
    raw = path.read_bytes()
    rows, torn = [], None
    lines = raw.splitlines(keepends=True)
    for index, line in enumerate(lines):
        try:
            row = json.loads(line)
        except (json.JSONDecodeError, UnicodeDecodeError):
            if index != len(lines) - 1 or line.endswith(b"\n"):
                raise ValueError(f"Corrupt ledger beyond a torn final row: {path}")
            torn = {"path": str(path), "original_sha256": digest(path),
                    "discarded_final_bytes_hex": line.hex(), "valid_rows": len(rows)}
            break
        rows.append(row)
    return rows, torn


def tree_hashes(root, *, exclude=()):
    root = Path(root)
    return {str(path.relative_to(root)): digest(path) for path in sorted(root.rglob("*"))
            if path.is_file() and path.name not in exclude}


def verify_hashes(root, files):
    root = Path(root).resolve()
    for relative, expected in files.items():
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or digest(path) != expected:
            raise ValueError(f"Sealed artifact changed: {path}")


def fingerprint(path):
    stat = Path(path).stat()
    return {"size_bytes": stat.st_size, "mtime_ns": stat.st_mtime_ns,
            "ctime_ns": stat.st_ctime_ns, "device": stat.st_dev, "inode": stat.st_ino}


class BudgetExhausted(TimeoutError):
    """The registered trajectory budget cannot fit another complete action."""


class Clock:
    def __init__(self, budget, *, previous_seconds=0.0, now=time.perf_counter):
        self.now = now
        self.started = now()
        self.previous_seconds = previous_seconds
        self.budget = budget

    def elapsed(self):
        return self.previous_seconds + self.now() - self.started

    def check(self, reserve=0.0):
        if self.elapsed() + reserve >= self.budget:
            raise BudgetExhausted("Cumulative trajectory allocation exhausted")


def reserve_seconds(durations, saves, *, bootstrap=30.0, minimum=5.0):
    """One rule for all arms; durations include synchronization and commit I/O."""
    update = max(durations[-5:], default=bootstrap)
    save = max(saves[-5:], default=0.0)
    return max(minimum, 2.0 * update + 1.0, 2.0 * save + 1.0)


def method_order(index, methods):
    offset = index % len(methods)
    return list(methods[offset:]) + list(methods[:offset])


def should_save(steps, last_saved_step, elapsed, last_saved_elapsed, reserve, endpoints,
                *, interval=5.0, smoke=False):
    """One wall-clock cadence for all arms, with preregistered cutoff protection."""
    if steps <= last_saved_step:
        return False
    return (smoke or last_saved_step == 0 or elapsed - last_saved_elapsed >= interval or
            any(0 <= cutoff - elapsed <= reserve for cutoff in endpoints))


def reconcile_costs(records):
    """Charge the maximum closed/open record per job; sum independent jobs."""
    jobs = {}
    for row in records:
        seconds = row["conservative_process_seconds"]
        if isinstance(seconds, bool) or not isinstance(seconds, (int, float)) or not math.isfinite(seconds) or seconds < 0:
            raise ValueError("Invalid process cost")
        key = row["job_id"]
        jobs[key] = max(jobs.get(key, 0.0), seconds)
    return {"jobs": jobs, "process_seconds": sum(jobs.values()),
            "gpu_hours": sum(jobs.values()) / 3600.0, "unique_jobs": len(jobs)}


def validate_commit(directory):
    directory = Path(directory)
    commit = read(directory / "commit.json")
    verify_hashes(directory, commit["files"])
    if set(commit["files"]) != {"state.pt", "candidate_float.wav", "snapshot.json"}:
        raise ValueError("Unexpected committed candidate artifact set")
    return read(directory / "snapshot.json")


def completed_commits(trajectory, stage):
    rows, torn = ledger(Path(trajectory) / "commits.jsonl")
    complete = []
    for row in rows:
        directory = Path(stage) / row["commit_path"]
        snapshot = validate_commit(directory)
        if digest(directory / "commit.json") != row["commit_sha256"]:
            raise ValueError("Commit receipt hash mismatch")
        if snapshot["steps"] != row["steps"]:
            raise ValueError("Commit receipt step mismatch")
        complete.append({**snapshot, **row})
    return complete, torn


def select_endpoints(commits, endpoints, *, trajectory_status="complete", reason=None,
                     failure_elapsed_seconds=None):
    """Only fully committed, completed-update waveforms before each cutoff qualify."""
    rows = []
    for cutoff in endpoints:
        eligible = [row for row in commits if row["steps"] > 0 and
                    row["elapsed_after_commit_seconds"] <= cutoff]
        chosen = max(eligible, key=lambda row: (row["elapsed_after_commit_seconds"], row["steps"]),
                     default=None)
        failed_by_cutoff = trajectory_status == "failed" and (
            failure_elapsed_seconds is None or failure_elapsed_seconds <= cutoff)
        if failed_by_cutoff:
            status, missing = "failed", reason or "algorithm_failure"
        elif chosen is not None:
            status, missing = "complete", None
        elif trajectory_status == "infra_unknown":
            status, missing = "infra_unknown", reason or "external_interruption_without_candidate"
        else:
            status, missing = "failed", "no_completed_update_saved_before_endpoint"
        # A candidate before an interruption is definitive only when its cutoff
        # has already been exhausted. Recovery supplies infra_unknown otherwise.
        rows.append({"endpoint_seconds": cutoff, "status": status, "missing_reason": missing,
                     "candidate": chosen})
    return rows


def score_summary(slots, attempts):
    """Keep all planned slots, retaining successful earlier reads on recovery."""
    by_slot = {}
    for row in attempts:
        key = row["slot_id"]
        old = by_slot.get(key)
        if old is not None and old["status"] == "complete":
            if row["status"] == "complete":
                raise ValueError(f"A completed decode was repeated: {key}")
            continue
        by_slot[key] = row
    planned = {slot["slot_id"] for slot in slots}
    if not set(by_slot).issubset(planned):
        raise ValueError("Unregistered score slot")
    rows = []
    for slot in slots:
        if slot["status"] != "complete":
            rows.append({**slot, "decode_attempted": False, "text": None, "token_ids": None,
                         "target_metrics": None, "primary_hit": False if slot["status"] == "failed" else None})
            continue
        row = by_slot.get(slot["slot_id"])
        rows.append(row if row else {**slot, "status": "infra_unknown", "missing_reason": "decode_unavailable",
                    "decode_attempted": False, "text": None, "token_ids": None, "target_metrics": None,
                    "primary_hit": None})
    return rows
