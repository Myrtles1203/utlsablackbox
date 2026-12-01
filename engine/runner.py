#!/usr/bin/env python3
"""CPU preparation/recovery and separately authorized five-method GPU workers."""
import time
PROCESS_STARTED = time.perf_counter()

import argparse
import gc
from pathlib import Path
import resource
import sys
import traceback

sys.dont_write_bytecode = True
from .shared import a, a18, backend_for, owned, plan, run_root
from .cpu_prepare import prepare, verify
from .policy import allocation, lock
from .runtime import exhausted_unknown, terminal, run_trajectory, seal, recover


def hardware(output, device, cfg, phase):
    a18.hardware_snapshot(output, device, phase, cfg)


def worker(job_path):
    job = a.read(job_path)
    stage, output = owned(job["stage"]), Path(job["output"])
    status, failure, backend = "infra_unknown", None, None
    phase = "verification"
    try:
        verify(stage)
        if output.parent != stage / "jobs" or a.digest(job["release_path"]) != job["release_sha256"]:
            raise ValueError("worker output or release changed")
        phase = "allocation"
        with lock("budget", blocking=True, stage=stage):
            grant = allocation(stage, job["release_path"], job["mode"], job["pair_id"], job["method"], current_job=job["job_id"])
        if (job["device"] != grant["device"] or job["input_seal_sha256"] != a.digest(stage / "input_seal.json")
                or job["hard_limit_seconds"] > grant["hard_limit_seconds"] + 1e-7
                or job["previous_charged_seconds"] != grant["previous_charged_seconds"]):
            raise ValueError("worker allocation or saved costs changed")
        cfg = a.read(stage / "config.json")
        if job["mode"] == "score" and not (stage / "generation/candidate_seal.json").exists():
            raise ValueError("every generation outcome must seal before scoring")
        phase = "before_cuda_hardware"
        hardware(output, job["device"], cfg, "before_cuda")
        phase = "environment"
        backend = backend_for(job["method"] if job["mode"] == "generate" else "utlsa")
        if a18.current_environment(backend) != a.read(stage / "input_seal.json")["environment"]:
            raise ValueError("frozen runtime environment changed")
        phase = "gpu_configuration"
        a18.configure_gpu(backend, job["device"], cfg)
        if job["mode"] == "generate":
            phase = "generation"
            status = run_trajectory(stage, job["pair_id"], job["method"], job, backend)["status"]
        else:
            phase = "scoring"
            a18.score_worker(stage, job, backend, slots=a.read(stage / "generation/score_slots.json")["rows"])
            status = "complete"
        phase = "after_work_hardware"
        hardware(output, job["device"], cfg, "after_work")
    except BaseException as error:
        status = "infra_unknown"
        failure = {"error": repr(error), "traceback": traceback.format_exc(), "status": status,
                   "job_id": job["job_id"], "phase": phase,
                   "post_work_hardware_check_failed": phase == "after_work_hardware"}
        a.write(output / "worker_failure.json", failure)
    finally:
        gc.collect()
        usage = resource.getrusage(resource.RUSAGE_SELF)
        a.write(output / "internal_cost.json", {"job_id": job["job_id"], "device": job["device"], "status": status,
                "conservative_process_seconds": time.perf_counter() - job["started_perf_counter"],
                "failure": failure, "cpu_user_seconds": usage.ru_utime, "cpu_system_seconds": usage.ru_stime,
                "nested_phases_not_added_again": True})
    return 0 if status == "complete" else 1


def launch(stage, release, mode, pair_id=None, method=None, device=None):
    stage = owned(stage)
    verify(stage)
    cfg = a.read(stage / "config.json")
    if mode == "generate":
        if (stage / "generation/candidate_seal.json").exists() or terminal(stage, pair_id, method):
            raise ValueError("sealed or terminal generation cannot restart")
        branch, _, _ = plan(stage, pair_id, method)
        for previous in cfg["branches"]:
            if (previous["pair_id"] == pair_id and previous["order"] < branch["order"]
                    and not terminal(stage, pair_id, previous["method"])
                    and not exhausted_unknown(stage, pair_id, previous["method"])):
                raise ValueError("respect the frozen rotating within-pair method order")
        registered_device = branch["device"]
    else:
        registered_device = cfg["score_device"]
        if not (stage / "generation/candidate_seal.json").exists():
            raise ValueError("uniform candidate seal required before every score job")
    if device != registered_device:
        raise ValueError("--device must equal the frozen pair/score routing")
    # This lock is shared by all new stages, rather than being stage-local.
    with lock("device-" + device.replace(":", ""), stage=stage):
        with lock("budget", blocking=True, stage=stage):
            grant = allocation(stage, release, mode, pair_id, method)
            from . import guard
            job = guard.create_job(stage, release, mode, grant, PROCESS_STARTED, pair_id, method)
        # A busy device is rejected by the worker before any CUDA initialization;
        # its startup is still charged. No foreign GPU process is ever changed.
        output, code = guard.run(job)
    print({"job": str(output), "exit_code": code})
    return code


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("prepare", "verify", "generate", "recover", "seal", "score", "_worker"))
    parser.add_argument("--stage-dir", type=Path)
    parser.add_argument("--work-dir", type=Path,
                        help="work root; stages conventionally live below <work-dir>/runs/")
    parser.add_argument("--run-name", default="stage",
                        help="stage name used when --stage-dir is omitted")
    parser.add_argument("--manifest", type=Path)
    parser.add_argument("--config", type=Path)
    parser.add_argument("--protocol", type=Path)
    parser.add_argument("--pair")
    parser.add_argument("--method")
    parser.add_argument("--device")
    parser.add_argument("--release", type=Path)
    parser.add_argument("--seal-unknown", action="store_true")
    parser.add_argument("--job", type=Path)
    args = parser.parse_args()
    if args.mode == "_worker":
        if not args.job:
            parser.error("--job required")
        return worker(args.job)
    stage_dir = args.stage_dir or run_root(args.work_dir) / args.run_name
    # CLI stages have one portable location convention.  The Python API remains
    # usable with an explicit temporary stage for CPU fixtures.
    stage_dir = owned(stage_dir, root=run_root(args.work_dir))
    if args.mode != "_worker" and stage_dir is None:
        parser.error("--stage-dir or --work-dir required")
    if args.mode == "prepare":
        if not all((args.manifest, args.config, args.protocol)):
            parser.error("prepare requires --manifest, --config, and --protocol")
        print(prepare(stage_dir, args.manifest, args.config, args.protocol))
    elif args.mode == "verify":
        verify(stage_dir)
        print("CPU seal/model-cache verification passed; no GPU release implied")
    elif args.mode == "recover":
        verify(stage_dir)
        print(recover(stage_dir))
    elif args.mode == "seal":
        verify(stage_dir)
        print(seal(stage_dir, seal_unknown=args.seal_unknown))
    else:
        if not args.release or not args.device or args.mode == "generate" and not all((args.pair, args.method)):
            parser.error("GPU modes require --release and --device; generate also needs --pair and --method")
        return launch(stage_dir, args.release, args.mode, args.pair, args.method, args.device)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
