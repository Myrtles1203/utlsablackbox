"""One independent wall-clock watchdog per job, with no ASR/CUDA imports."""
from __future__ import annotations

import os
from pathlib import Path
import resource
import signal
import subprocess
import sys
import time
import uuid

from .shared import EXPORT_ROOT, a
from .policy import process_token


def create_job(stage, release, mode, grant, process_started, pair_id=None, method=None):
    stage = Path(stage)
    output = stage / "jobs" / (mode + "-" + uuid.uuid4().hex)
    output.mkdir(parents=True)
    job = {"schema": 1, **grant, "job_id": str(output.resolve()), "stage": str(stage.resolve()),
           "output": str(output.resolve()), "mode": mode, "pair_id": pair_id, "method": method,
           "release_path": str(Path(release).resolve()), "release_sha256": a.digest(release),
           "input_seal_sha256": a.digest(stage / "input_seal.json"),
           "started_perf_counter": process_started,
           "started_unix": time.time() - (time.perf_counter() - process_started),
           "guard_pid": os.getpid(), "guard_process_token": process_token(os.getpid())}
    a.write(output / "job.json", job)
    return job


def run(job):
    output = Path(job["output"])
    command = [sys.executable, "-B", "-m", "engine",
               "_worker", "--job", str(output / "job.json")]
    a.write(output / "command.json", {"argv": command, "python": sys.executable,
                                     "watchdog": "separate process, entire worker process group"})
    usage_before = resource.getrusage(resource.RUSAGE_CHILDREN)
    child, returncode, killed, failure = None, None, False, None
    status = "infra_unknown"
    try:
        with (output / "stdout.log").open("xb") as stdout, (output / "stderr.log").open("xb") as stderr:
            child = subprocess.Popen(command, stdout=stdout, stderr=stderr,
                                     cwd=EXPORT_ROOT, start_new_session=True)
            a.write(output / "child.json", {"pid": child.pid, "process_token": process_token(child.pid), "unix_time": time.time()})
            remaining = max(.001, job["hard_limit_seconds"] - (time.perf_counter() - job["started_perf_counter"]))
            try:
                returncode = child.wait(timeout=remaining)
                status = "complete" if returncode == 0 else "worker_failed"
            except subprocess.TimeoutExpired:
                os.killpg(child.pid, signal.SIGKILL)
                returncode = child.wait()
                killed, status = True, "external_hard_limit"
    except BaseException as error:
        failure = repr(error)
        if child is not None and child.poll() is None:
            os.killpg(child.pid, signal.SIGKILL)
            returncode = child.wait()
    finally:
        # Reap/terminate only this worker's own session, never a foreign process.
        if child is not None:
            try:
                os.killpg(child.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
        own = resource.getrusage(resource.RUSAGE_SELF)
        after = resource.getrusage(resource.RUSAGE_CHILDREN)
        elapsed = time.perf_counter() - job["started_perf_counter"]
        a.write(output / "external_time.json", {"schema": 1, "job_id": job["job_id"], "device": job["device"],
                "elapsed_seconds": elapsed, "conservative_process_seconds": elapsed, "status": status,
                "exit_code": returncode, "killed_by_guard": killed, "failure": failure,
                "started_unix": job["started_unix"], "finished_unix": time.time(),
                "hard_limit_seconds": job["hard_limit_seconds"],
                "cpu_user_seconds": own.ru_utime + after.ru_utime - usage_before.ru_utime,
                "cpu_system_seconds": own.ru_stime + after.ru_stime - usage_before.ru_stime,
                "includes_startup_import_load_setup_restore_save_failed_attempts": True,
                "nested_phases_not_added_again": True})
    return output, returncode
