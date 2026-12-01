"""Portable runner helpers; ASR and CUDA are accessed through an explicit backend.

Checkpoint publication and scoring retain the archived runner protocol.  GPU
identity and power are observed on this host and never changed by the runner.
"""
from __future__ import annotations

import csv
import gc
import io
import math
import os
from pathlib import Path
import platform
import subprocess
import sys
import time
import traceback

from .artifacts import (append, digest, fsync_directory, ledger, read,
                        score_summary, verify_hashes, write)

HARDWARE_VALIDATION_FAILURE_REASON = "registered_hardware_validation_failed_after_work"


def post_work_hardware_failure(output, job_id):
    """Read a durable worker validation failure without changing raw results."""
    path = Path(output) / "worker_failure.json"
    if not path.exists():
        return None
    failure = read(path)
    if failure.get("post_work_hardware_check_failed") is not True:
        return None
    if failure.get("job_id") != job_id:
        raise ValueError("hardware validation failure belongs to a different job")
    return failure


def default_config():
    """Algorithm defaults with no inherited host, device, or power identity."""
    return {"schema": 1, "seed": 0, "epsilon": 0.05,
            "utlsa_step_size": 0.003, "surrogates": ["base", "small", "medium"],
            "scoring_models": ["base", "small", "medium", "large-v3"],
            "minimum_reserve_seconds": 5.0, "bootstrap_update_seconds": 30.0,
            "dtype": "float32", "attention": "sdpa", "tf32": False,
            "cpu_threads": 1, "gpu_name": "NVIDIA GeForce RTX 3090",
            "decoding": {"language": "en", "task": "transcribe", "do_sample": False,
                         "num_beams": 1, "max_new_tokens": 128,
                         "return_timestamps": False}}


def current_environment(backend):
    """Record the native installation used to prepare this host's fresh seal."""
    return {"python": sys.version, "executable": str(Path(sys.executable).resolve()),
            "host": platform.node(), "platform": platform.platform(),
            "machine": platform.machine(), "libc": list(platform.libc_ver()),
            "torch": str(backend.torch.__version__),
            "transformers": str(backend.helpers.transformers.__version__),
            "torchaudio": str(backend.helpers.torchaudio.__version__),
            "numpy": str(backend.np.__version__), "soundfile": str(backend.sf.__version__),
            "cuda_toolkit": backend.torch.version.cuda,
            "cuda_device_order": os.environ.get("CUDA_DEVICE_ORDER"),
            "cuda_visible_devices": os.environ.get("CUDA_VISIBLE_DEVICES")}


def _smi(arguments):
    return subprocess.check_output(["nvidia-smi", *arguments], text=True, timeout=10)


def _physical_selector(device):
    index = int(str(device).split(":")[-1])
    visible = os.environ.get("CUDA_VISIBLE_DEVICES")
    if visible is None:
        return str(index)
    entries = [entry.strip() for entry in visible.split(",") if entry.strip()]
    if index >= len(entries) or entries[index] == "-1":
        raise ValueError(f"{device} is not visible through CUDA_VISIBLE_DEVICES")
    return entries[index]


def probe_device(device):
    """Observe a logical CUDA device with nvidia-smi, without CUDA initialization.

    CPU-only callers can inject a probe provider into ``engine.prepare``.  An
    unavailable GPU is represented explicitly; it is never assigned a power
    value from the development machine.
    """
    result = {"device": str(device), "probe_source": "nvidia-smi", "probe_error": None,
              "power_limit_watts": None}
    try:
        selector = _physical_selector(device)
        raw = _smi(["--query-gpu=index,uuid,name,power.limit,memory.total,memory.used,utilization.gpu",
                    "--format=csv,noheader,nounits"])
        rows = [[field.strip() for field in row] for row in csv.reader(io.StringIO(raw)) if row]
        matches = [row for row in rows if row[0] == selector or row[1].startswith(selector)]
        if len(matches) != 1:
            raise ValueError(f"cannot uniquely resolve {device} to physical GPU {selector!r}")
        row = matches[0]
        power = float(row[3])
        if not math.isfinite(power) or power <= 0:
            raise ValueError("GPU did not report a finite positive power limit")
        result.update(physical_index=int(row[0]), uuid=row[1], name=row[2],
                      power_limit_watts=power, memory_total_mib=float(row[4]),
                      memory_used_mib=float(row[5]), utilization_percent=float(row[6]))
    except (OSError, subprocess.SubprocessError, ValueError, IndexError) as error:
        result["probe_error"] = repr(error)
    return result


def hardware_snapshot(output, device, phase, config):
    """Check registered host observations and disclose current compute users."""
    current = probe_device(device)
    processes, process_error = "", None
    try:
        processes = _smi(["--query-compute-apps=pid,gpu_uuid,used_memory",
                          "--format=csv,noheader,nounits"])
    except (OSError, subprocess.SubprocessError) as error:
        process_error = repr(error)
    append(Path(output) / "hardware.jsonl", {"unix_time": time.time(), "phase": phase,
           **current, "compute_processes": processes, "process_probe_error": process_error})
    frozen = config.get("device_probes", {}).get(device, {})
    if current.get("probe_error") or frozen.get("probe_error") or not frozen:
        raise RuntimeError("registered GPU probe is unavailable; prepare on this host again")
    if (current.get("uuid") != frozen.get("uuid") or current.get("name") != frozen.get("name")
            or current.get("name") != config["gpu_name"]
            or abs(current["power_limit_watts"] - frozen["power_limit_watts"]) > 0.1):
        raise RuntimeError("registered GPU identity or observed power limit changed")
    if process_error:
        raise RuntimeError("cannot establish current GPU process ownership")
    if phase == "before_cuda" and any(
            len(row) > 1 and row[1].strip() == current["uuid"]
            for row in csv.reader(io.StringIO(processes))):
        raise RuntimeError("registered GPU already has a compute process")


def configure_gpu(backend, device, config):
    torch = backend.torch
    torch.set_num_threads(config["cpu_threads"])
    torch.cuda.set_device(device)
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.backends.cudnn.allow_tf32 = False
    torch.set_float32_matmul_precision("highest")


def save_snapshot(stage, attempt, adapter, source, clock, identity, backend, progress,
                  *, previous, elapsed_update, durations, saves):
    tick = clock.now()
    index = adapter.steps
    destination = attempt / "snapshots" / f"update-{index:06d}"
    destination.parent.mkdir(exist_ok=True)
    partial = destination.with_name(".partial-" + destination.name)
    partial.mkdir()
    state = {"schema": 1, "identity": identity, "adapter": backend.all_cpu(adapter.state_dict()),
        "rng": backend.rng_state(source.device), "steps": adapter.steps,
        "previous_candidate_tensor_sha256": previous,
        "elapsed_before_snapshot_seconds": clock.elapsed(), "progress": progress,
        "durations": durations, "save_durations": saves}
    state_path = partial / "state.pt"
    with state_path.open("xb") as stream:
        backend.torch.save(state, stream)
        stream.flush()
        os.fsync(stream.fileno())
    waveform = adapter.waveform().cpu()
    diagnostics = backend.validate_waveform(source.detach().cpu(), waveform, identity["epsilon"])
    audio_path = partial / "candidate_float.wav"
    backend.sf.write(audio_path, waveform.squeeze(0).numpy(), 16000, subtype="FLOAT")
    with audio_path.open("rb") as stream:
        os.fsync(stream.fileno())
    if not backend.torch.equal(backend.audio(audio_path), waveform):
        raise ValueError("FLOAT WAV did not preserve exact waveform samples")
    snapshot = {**identity, "steps": adapter.steps, "candidate_path":
        str((destination / audio_path.name).relative_to(stage)), "candidate_sha256": digest(audio_path),
        "candidate_tensor_sha256": backend.tensor_sha(waveform),
        "state_path": str((destination / "state.pt").relative_to(stage)),
        "state_sha256": digest(state_path), "update_compute_seconds": elapsed_update,
        "elapsed_before_save_seconds": tick - clock.started + clock.previous_seconds,
        **diagnostics}
    write(partial / "snapshot.json", snapshot)
    write(partial / "commit.json", {"schema": 1,
        "files": {name: digest(partial / name) for name in ("state.pt", "candidate_float.wav", "snapshot.json")}})
    fsync_directory(partial)
    os.rename(partial, destination)
    fsync_directory(destination.parent)
    primary = {"steps": adapter.steps, "commit_path": str(destination.relative_to(stage)),
        "commit_sha256": digest(destination / "commit.json")}
    # The primary durable receipt is part of committing a candidate. Its timing
    # is sampled AFTER append+fsync, never before or from update completion.
    append(attempt / "commit_receipts.jsonl", primary)
    completed_at = clock.elapsed()
    receipt = {**primary, "elapsed_after_commit_seconds": completed_at,
        "save_seconds": clock.now() - tick,
        "commit_bytes": sum(path.stat().st_size for path in destination.iterdir())}
    append(attempt / "commits.jsonl", receipt)
    receipt["save_seconds_including_timing_ack"] = clock.now() - tick
    return receipt


def score_attempt_rows(stage, *, smoke=False):
    root = Path(stage) / ("smoke/scoring" if smoke else "scoring")
    rows, torn = [], []
    for path in sorted(root.glob("attempts/*/rows.jsonl")):
        current, tail = ledger(path)
        for row in current:
            failure = post_work_hardware_failure(Path(stage) / "jobs" / path.parent.name, row["job_id"])
            if failure:
                row = {**row, "status": "infra_unknown", "failure_category": "infrastructure",
                       "missing_reason": HARDWARE_VALIDATION_FAILURE_REASON, "primary_hit": None,
                       "post_work_hardware_check_failed": True, "hardware_validation_failure": failure}
            rows.append(row)
        if tail:
            torn.append(tail)
    return rows, torn


def score_worker(stage, job, backend, *, slots=None, smoke=False):
    stage = Path(stage)
    config = read(stage / "config.json")
    generation = stage / ("smoke" if smoke else "generation")
    candidate_seal = generation / "candidate_seal.json"
    seal = read(candidate_seal)
    verify_hashes(stage, seal["files"])
    slots = slots if slots is not None else read(generation / "score_slots.json")["rows"]
    output = stage / ("smoke/scoring" if smoke else "scoring") / "attempts" / Path(job["output"]).name
    output.mkdir(parents=True)
    attempts, _ = score_attempt_rows(stage, smoke=smoke)
    completed = {row["slot_id"] for row in attempts if row["status"] == "complete"}
    models = config["surrogates"] if smoke else config["scoring_models"]
    for name in models:
        requested = [slot for slot in slots if slot["model"] == name and
                     slot["slot_id"] not in completed and slot["status"] == "complete"]
        if not requested:
            continue
        if smoke and name == "large-v3":
            raise ValueError("The smoke release never permits victim decoding")
        model, processor = None, None
        try:
            if time.perf_counter() - job["started_perf_counter"] > job["hard_limit_seconds"] - 15:
                break
            model = backend.helpers.load_models([name], job["device"], output / f"loading-{name}.json")[name]
            processor = backend.helpers.WhisperProcessor.from_pretrained(backend.MODELS[name], local_files_only=True)
            for slot in requested:
                if time.perf_counter() - job["started_perf_counter"] > job["hard_limit_seconds"] - 5:
                    break
                tick = time.perf_counter()
                row = {**slot, "status": "infra_unknown", "failure_category": "infrastructure",
                    "text": None, "token_ids": None, "target_metrics": None, "reference_metrics": None,
                    "primary_hit": None, "decode_attempted": False, "victim_queries": 0,
                    "proxy_decode_queries": 0, "candidate_seal_sha256": digest(candidate_seal),
                    "job_id": job["job_id"]}
                try:
                    path = stage / slot["candidate_path"]
                    if digest(path) != slot["candidate_sha256"]:
                        raise ValueError("Candidate changed after generation seal")
                    waveform = backend.audio(path)
                    features = processor(waveform.squeeze(0).numpy(), sampling_rate=16000,
                                         return_tensors="pt").input_features.to(job["device"])
                    row.update(decode_attempted=True, victim_queries=int(name == "large-v3"),
                               proxy_decode_queries=int(name != "large-v3"))
                    # Write a durable query-start record before generate, so a
                    # killed worker's actual query remains in the ledger.
                    append(output / "query_starts.jsonl", {"slot_id": slot["slot_id"],
                        "model": name, "victim_queries": row["victim_queries"],
                        "proxy_decode_queries": row["proxy_decode_queries"], "job_id": job["job_id"],
                        "unix_time": time.time(), "candidate_sha256": slot["candidate_sha256"]})
                    with backend.torch.inference_mode():
                        ids = model.generate(features, **config["decoding"])
                    backend.synchronize(job["device"])
                    text = processor.batch_decode(ids, skip_special_tokens=True)[0]
                    target_metrics = backend.metrics(text, slot["target_text"])
                    truncated = ids.shape[-1] >= config["decoding"]["max_new_tokens"] and \
                                ids[0, -1].item() != model.config.eos_token_id
                    row.update(status="complete", failure_category=None, missing_reason=None,
                        text=text, token_ids=ids[0].tolist(), target_metrics=target_metrics,
                        reference_metrics=backend.metrics(text, slot["reference_text"]),
                        primary_hit=target_metrics["word_exact"] and not truncated,
                        possibly_truncated=truncated)
                except Exception as error:
                    row.update(missing_reason=repr(error), traceback=traceback.format_exc())
                row["query_wall_seconds"] = time.perf_counter() - tick
                append(output / "rows.jsonl", row)
        except Exception as error:
            write(output / f"failure-{name}.json", {"error": repr(error), "traceback": traceback.format_exc(),
                "failure_category": "infrastructure", "registered_slots_retained": True})
        finally:
            del model, processor
            gc.collect()
            backend.torch.cuda.empty_cache()
    rows, _ = score_attempt_rows(stage, smoke=smoke)
    return score_summary(slots, rows)
