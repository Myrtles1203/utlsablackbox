"""Time-budget trajectories and CPU recovery over the frozen five algorithms."""
from __future__ import annotations

from collections import Counter
from pathlib import Path
import time
import traceback

from .shared import METHODS, a, a18, make_adapter, plan
from .policy import MINIMUM_ALLOCATION_SECONDS, assert_closed, costs, job_cost


def attempts(stage, branch_id):
    return sorted((Path(stage) / "generation/trajectories" / branch_id).glob("attempts/attempt-*/started.json"))


def history(stage, branch_id):
    commits, results, torn = [], [], []
    for started in attempts(stage, branch_id):
        rows, tail = a.completed_commits(started.parent, stage)
        acknowledgements, tail2 = a.ledger(started.parent / "acknowledgements.jsonl")
        closures, tail3 = a.ledger(started.parent / "ack_closure_times.jsonl")
        ack_by_hash = {row["commit_sha256"]: row for row in acknowledgements}
        closed_by_hash = {row["commit_sha256"]: row for row in closures}
        if len(ack_by_hash) != len(acknowledgements) or len(closed_by_hash) != len(closures):
            raise ValueError("duplicate checkpoint acknowledgement")
        for row in rows:
            ack, closure = ack_by_hash.get(row["commit_sha256"]), closed_by_hash.get(row["commit_sha256"])
            if ack is None or closure is None:
                continue
            if (ack["steps"] != row["steps"] or closure["steps"] != row["steps"]
                    or closure["ack_sha256"] != ack["ack_sha256"]):
                raise ValueError("checkpoint acknowledgement identity mismatch")
            ack_path = Path(stage) / row["commit_path"] / "acknowledgement.json"
            if (a.digest(ack_path) != ack["ack_sha256"] or a.read(ack_path) !=
                    {"steps": row["steps"], "commit_sha256": row["commit_sha256"]}):
                raise ValueError("durable acknowledgement changed")
            import math
            if not math.isfinite(closure["elapsed_after_full_ACK_seconds"]) or closure["elapsed_after_full_ACK_seconds"] < row["elapsed_after_commit_seconds"]:
                raise ValueError("invalid post-ACK clock")
            commits.append({**row, "elapsed_after_commit_seconds": closure["elapsed_after_full_ACK_seconds"],
                            "selection_eligible": True})
        torn.extend(t for t in (tail, tail2, tail3) if t)
        info = a.read(started)
        hardware_failure = (a18.post_work_hardware_failure(info["job_output"], info["job_id"])
                            if info.get("job_output") and info.get("job_id") else None)
        result_path, recovered_path = started.parent / "result.json", started.parent / "recovered_interruption.json"
        result = a.read(result_path) if result_path.exists() else None
        if recovered_path.exists():
            recovered = a.read(recovered_path)
            if not result or result["status"] == "infra_unknown" or recovered.get("post_work_hardware_check_failed"):
                result = recovered
        if hardware_failure:
            result = {**(result or {}), "status": "infra_unknown",
                      "reason": a18.HARDWARE_VALIDATION_FAILURE_REASON,
                      "post_work_hardware_check_failed": True, "hardware_validation_failure": hardware_failure}
        if result:
            results.append(result)
        else:
            results.append({"status": "infra_unknown", "reason": "external_guard_not_recovered"})
    return commits, results, torn


def terminal(stage, pair_id, method):
    branch, _, _ = plan(stage, pair_id, method)
    _, results, _ = history(stage, branch["id"])
    return results[-1] if results and results[-1]["status"] in ("complete", "failed") else None


def _formal_generation(cfg):
    return (cfg["expected_pairs"] == 100 and len(cfg["methods"]) == len(METHODS)
            and set(cfg["methods"]) == set(METHODS))


def exhausted_unknown(stage, pair_id, method):
    """Allow formal scheduling past a closed unknown with no allocatable time.

    The outcome remains infrastructure-unknown. Calibration cannot use this
    exception, and an unknown with more than the allocator's one-second minimum
    still requires resumption from its saved state.
    """
    stage = Path(stage)
    branch, _, cfg = plan(stage, pair_id, method)
    if not _formal_generation(cfg):
        return False
    _, results, _ = history(stage, branch["id"])
    if results and results[-1]["status"] != "infra_unknown":
        return False
    try:
        assert_closed(stage, branch_id=branch["id"])
    except ValueError:
        return False
    charges = []
    for path in (stage / "jobs").glob("*/job.json"):
        job = a.read(path)
        if job.get("mode") == "generate" and job.get("branch") == branch["id"]:
            charges.append({"job_id": job["job_id"], "conservative_process_seconds": job_cost(path.parent)})
    charged = a.reconcile_costs(charges)["process_seconds"]
    return bool(charges) and cfg["trajectory_budget_seconds"] - charged <= MINIMUM_ALLOCATION_SECONDS


def last_checkpoint(commits, budget):
    return max((row for row in commits if row["elapsed_after_commit_seconds"] <= budget),
               key=lambda row: (row["elapsed_after_commit_seconds"], row["steps"]), default=None)


def endpoints(stage, pair_id, method):
    branch, pair, cfg = plan(stage, pair_id, method)
    commits, results, torn = history(stage, branch["id"])
    result = results[-1] if results else {"status": "infra_unknown", "reason": "not_started"}
    rows = []
    for cutoff in [*cfg["auxiliary_endpoints_seconds"], cfg["trajectory_budget_seconds"]]:
        selected = last_checkpoint(commits, cutoff)
        status, reason = result["status"], result.get("reason")
        if status == "failed" and result.get("failure_elapsed_seconds", 0.) > cutoff and selected:
            status, reason = "complete", None
        if status == "complete" and selected is None:
            status, reason = "failed", "no_completed_update_ACK_inside_budget"
        if (status == "infra_unknown" and cutoff < cfg["trajectory_budget_seconds"]
                and result.get("cumulative_seconds", 0.) >= cutoff and selected):
            status, reason = "complete", None
        row = {**branch, "pair": pair_id, "target_id": pair["target_id"], "speaker_id": pair["speaker_id"],
               "endpoint_seconds": cutoff, "primary_endpoint": cutoff == cfg["trajectory_budget_seconds"],
               "status": status, "missing_reason": reason if status != "complete" else None,
               "failure_category": "algorithm" if status == "failed" else "infrastructure" if status == "infra_unknown" else None,
               "epsilon": cfg["epsilon"], "learning_rate": cfg["learning_rates"][method], "seed": cfg["seeds"][method],
               "candidate_path": selected["candidate_path"] if selected else None,
               "candidate_sha256": selected["candidate_sha256"] if selected else None,
               "state_path": selected["state_path"] if selected else None,
               "state_sha256": selected["state_sha256"] if selected else None,
               "metadata_path": str(Path(selected["candidate_path"]).with_name("snapshot.json")) if selected else None,
               "steps": selected["steps"] if selected else 0,
               "elapsed_after_commit_seconds": selected["elapsed_after_commit_seconds"] if selected else None,
               "target_text": pair["target_text"], "reference_text": pair["target_text"], "kind": "endpoint"}
        row["metadata_sha256"] = a.digest(Path(stage) / row["metadata_path"]) if selected else None
        rows.append(row)
    return rows, result, torn


def full_ack(stage, attempt, receipt, clock):
    """Post-fsync clock: a snapshot or a primary receipt alone cannot qualify.

    acknowledgement.json is the full durable ACK. The closure ledger is timing
    evidence sampled strictly after that ACK and its ledger entry have fsynced.
    A torn/missing closure record makes the snapshot ineligible for selection.
    """
    ack_path = Path(stage) / receipt["commit_path"] / "acknowledgement.json"
    ack = {"steps": receipt["steps"], "commit_sha256": receipt["commit_sha256"]}
    a.write(ack_path, ack)
    record = {**ack, "ack_sha256": a.digest(ack_path)}
    a.append(attempt / "acknowledgements.jsonl", record)
    closed_at = clock.elapsed()
    a.append(attempt / "ack_closure_times.jsonl", {**record, "elapsed_after_full_ACK_seconds": closed_at})
    return closed_at


def known_algorithm_failure(error, phase):
    """Conservative preregistered classification; I/O/OOM stay unknown."""
    cause = error
    while cause.__cause__ is not None:
        cause = cause.__cause__
    if phase == "update" and isinstance(cause, (ValueError, FloatingPointError)) and "nonfinite" in str(cause).lower():
        return True
    if phase == "update" and isinstance(cause, AssertionError):
        frames = traceback.extract_tb(cause.__traceback__)
        return any(frame.name == "update" and frame.filename.endswith("utlsa_core/update.py")
                   and frame.line and "assert" in frame.line and ("gradient" in frame.line or "magnitude" in frame.line)
                   for frame in frames)
    return phase == "checkpoint" and isinstance(cause, ValueError) and str(cause) in (
        "Invalid candidate shape/values", "Candidate violates registered waveform bounds")


def run_trajectory(stage, pair_id, method, job, backend, *, load_models=None, now=time.perf_counter):
    stage = Path(stage)
    branch, pair, cfg = plan(stage, pair_id, method)
    if terminal(stage, pair_id, method):
        raise ValueError("terminal trajectories have no numerical retry or fresh restart")
    prior_attempts = attempts(stage, branch["id"])
    if prior_attempts and not (prior_attempts[-1].parent / "recovered_interruption.json").exists():
        raise ValueError("CPU recover must close an interrupted attempt before same-state resumption")
    commits, _, _ = history(stage, branch["id"])
    restored = last_checkpoint(commits, cfg["trajectory_budget_seconds"])
    folder = stage / "generation/trajectories" / branch["id"] / "attempts" / f"attempt-{len(prior_attempts)+1:03d}"
    folder.mkdir(parents=True)
    old = pair["initial"][method]
    identity = {**branch, "version": cfg["version"], "epsilon": cfg["epsilon"], "seed": cfg["seeds"][method],
                "learning_rate": cfg["learning_rates"][method], "source_sha256": pair["source"]["sha256"],
                "target_sha256": pair["target"]["sha256"], "initial_state_sha256": old["state_sha256"],
                "input_seal_sha256": a.digest(stage / "input_seal.json"),
                "trajectory_budget_seconds": cfg["trajectory_budget_seconds"]}
    a.write(folder / "started.json", {"identity": identity, "job_id": job["job_id"], "job_output": job["output"],
                                      "previous_charged_seconds": job["previous_charged_seconds"],
                                      "resume_checkpoint": restored["state_path"] if restored else old["state_path"]})
    clock = a.Clock(cfg["trajectory_budget_seconds"], previous_seconds=job["previous_charged_seconds"], now=now)
    clock.started = job["started_perf_counter"]
    counters, per_proxy = Counter(), {name: Counter() for name in cfg["surrogates"]}
    adapter = source = None
    models, diagnostics, failure = None, None, None
    durations, saves, receipts = [], [], []
    status, reason, failed_at = "complete", "registered_time_budget_protection", None
    start_steps, saved_step, saved_at = 0, 0, job["previous_charged_seconds"]
    update_seconds, previous_hash = 0., None
    phase = "model_loading"

    def record(event, name, **details):
        count = details.get("calls", 1)
        counters[event] += count
        per_proxy[name][event] += count
        a.append(folder / "model_calls.jsonl", {"event": event, "model": name,
                  "step": adapter.steps + 1 if adapter else 0, "cumulative_seconds": clock.elapsed(), **details})

    def save():
        nonlocal saved_at, saved_step, phase
        phase = "checkpoint"
        tick = now()
        receipt = a18.save_snapshot(stage, folder, adapter, source, clock, identity, backend, diagnostics,
                                   previous=previous_hash, elapsed_update=update_seconds, durations=durations, saves=saves)
        saved_at = full_ack(stage, folder, receipt, clock)
        saved_step = adapter.steps
        saves.append(now() - tick)
        receipts.append({**receipt, "elapsed_after_full_ACK_seconds": saved_at})
        phase = "update"

    try:
        clock.check(cfg["minimum_reserve_seconds"])
        # The clock already includes interpreter start, backend import and all
        # model loading, target cache setup, restoration and durable checkpoint I/O.
        loader = load_models or backend.helpers.load_models
        models = loader(cfg["surrogates"], job["device"], Path(job["output"]) / "loading.json")
        clock.check(cfg["minimum_reserve_seconds"])
        phase = "audio_loading"
        source = backend.audio(stage / pair["source"]["path"]).to(job["device"])
        target = backend.audio(stage / pair["target"]["path"]).to(job["device"])
        state_path = restored["state_path"] if restored else old["state_path"]
        phase = "restore"
        state = backend.torch.load(stage / state_path, map_location="cpu", weights_only=False)
        if state["identity"] != (identity if restored else old["identity"]):
            raise ValueError("saved full-state identity changed")
        adapter = make_adapter(backend, method, source, state["adapter"], cfg)
        if adapter.steps != state["steps"]:
            raise ValueError("saved full-state update count mismatch")
        objectives = backend.Objectives(models, job["device"], a.read(stage / "tokens.json"), record, clock,
                                        minimum_reserve=cfg["minimum_reserve_seconds"])
        phase = "target_setup"
        objectives.setup(method, target, pair_id)
        # Target setup may use RNG. Restore all run RNG streams only afterwards.
        backend.restore_rng(state["rng"], job["device"])
        if not restored and str(job["device"]).startswith("cuda"):
            with backend.torch.cuda.device(job["device"]):
                backend.torch.cuda.manual_seed(cfg["seeds"][method])
        durations, saves = list(state["durations"]), list(state["save_durations"])
        start_steps = saved_step = adapter.steps
        saved_at = restored["elapsed_after_commit_seconds"] if restored else 0.
        a.write(folder / "setup.json", {"steps": adapter.steps, "cumulative_seconds": clock.elapsed(),
                                      "restored_state_path": state_path, "restored_state_sha256": a.digest(stage / state_path),
                                      "same_saved_optimizer_and_RNG": True, "fresh_draw_on_resume": False,
                                      "initial_CUDA_seed_only_on_first_start": not bool(restored),
                                      "ensemble_config": cfg["ensemble_configs"].get(method),
                                      "learning_rate": cfg["learning_rates"][method]})
        while True:
            reserve = a.reserve_seconds(durations, saves, bootstrap=cfg["bootstrap_update_seconds"],
                                        minimum=cfg["minimum_reserve_seconds"])
            if clock.elapsed() + reserve >= clock.budget:
                save_reserve = max(cfg["minimum_reserve_seconds"], 2 * max(saves[-5:], default=1.) + 1.)
                if adapter.steps > saved_step and clock.elapsed() + save_reserve < clock.budget:
                    save()
                break
            tick = now()
            previous_hash = backend.tensor_sha(adapter.waveform())
            before_backward = {name: per_proxy[name]["objective_backward_started"] for name in per_proxy}
            phase = "update"
            diagnostics = (adapter.step(objectives, smoke=adapter.steps < 2) if method == "utlsa" else
                           adapter.step(lambda name, waveform: objectives.loss(name, "decoder_ce", waveform)))
            backend.synchronize(job["device"])
            update_seconds = now() - tick
            for name in per_proxy:
                completed = per_proxy[name]["objective_backward_started"] - before_backward[name]
                if completed:
                    record("objective_backward_completed", name, calls=completed)
            saved_now = a.should_save(adapter.steps, saved_step, clock.elapsed(), saved_at, reserve,
                                     [*cfg["auxiliary_endpoints_seconds"], clock.budget], interval=60.)
            if saved_now:
                save()
            durations.append(now() - tick)
            phase = "progress_io"
            a.append(folder / "progress.jsonl", {"steps": adapter.steps, "cumulative_seconds": clock.elapsed(),
                      "full_update_and_save_seconds": durations[-1], "saved": saved_now, "diagnostics": diagnostics})
            if adapter.steps in cfg["milestones_updates"]:
                a.append(folder / "milestones.jsonl", {"steps": adapter.steps, "cumulative_seconds": clock.elapsed(),
                                                       "stops_trajectory": False})
    except Exception as error:
        cause = error
        while cause.__cause__ is not None:
            cause = cause.__cause__
        if isinstance(cause, a.BudgetExhausted):
            reason = "registered_deadline_during_partial_action"
        else:
            known_failure = known_algorithm_failure(error, phase)
            status = "failed" if known_failure else "infra_unknown"
            reason = "known_numerical_or_algorithm_failure" if known_failure else "unresolved_runtime_resource_or_IO_failure"
            failed_at = clock.elapsed() if known_failure else None
            failure = {"error": repr(error), "traceback": traceback.format_exc(),
                       "adapter_diagnostics": getattr(error, "diagnostics", None), "phase": phase,
                       "status": status, "known_algorithm_failure": known_failure}
            a.write(folder / "failure.json", failure)
            if adapter is not None:
                backend.torch.save({"identity": identity, "adapter": backend.all_cpu(adapter.state_dict()),
                                    "rng": backend.rng_state(job["device"]), "steps": adapter.steps,
                                    "terminal_failure_no_retry": known_failure}, folder / "failure_state.pt")
    result = {**identity, "status": status, "reason": reason, "failure": failure,
              "failure_elapsed_seconds": failed_at, "steps_in_memory": adapter.steps if adapter else 0,
              "completed_updates_this_attempt": max(0, adapter.steps - start_steps) if adapter else 0,
              "cumulative_seconds": clock.elapsed(), "previous_charged_seconds": job["previous_charged_seconds"],
              "model_calls_this_attempt": dict(counters), "model_calls_by_proxy_this_attempt": {n: dict(c) for n, c in per_proxy.items()},
              "full_ACKs_this_attempt": receipts, "generation_decode_queries": 0,
              "checkpoint_count": len(receipts), "checkpoint_bytes": sum(r["commit_bytes"] for r in receipts),
              "failed_attempts_charged": True, "no_update_hard_stop": True}
    if status == "complete" and not last_checkpoint([*commits, *[{**r, "elapsed_after_commit_seconds": r["elapsed_after_full_ACK_seconds"]} for r in receipts]], clock.budget):
        result.update(status="failed", reason="no_complete_update_ACK_fit_registered_budget", failure_elapsed_seconds=clock.elapsed())
    a.write(folder / "result.json", result)
    return result


def make_score_slots(stage, endpoint_rows):
    stage = Path(stage)
    cfg, pairs = a.read(stage / "config.json"), a.read(stage / "pairs.json")["pairs"]
    entries = [{**row, "id": row["id"] + "--" + str(row["endpoint_seconds"])}
               for row in endpoint_rows if row["primary_endpoint"]]
    targets = {}
    for pair in pairs:
        entries.append({"id": pair["id"] + "--clean-source", "pair": pair["id"], "pair_id": pair["id"],
                        "speaker_id": pair["speaker_id"], "target_id": pair["target_id"], "kind": "clean_source",
                        "method": None, "endpoint_seconds": None, "status": "complete", "missing_reason": None,
                        "failure_category": None, "candidate_path": pair["source"]["path"],
                        "candidate_sha256": pair["source"]["sha256"], "target_text": pair["target_text"],
                        "reference_text": pair["source_reference"]})
        targets.setdefault(pair["target_id"], pair)
    for target_id, pair in targets.items():
        entries.append({"id": target_id + "--clean-target", "pair": None, "pair_id": None, "target_id": target_id,
                        "kind": "clean_target", "method": None, "endpoint_seconds": None, "status": "complete",
                        "missing_reason": None, "failure_category": None, "candidate_path": pair["target"]["path"],
                        "candidate_sha256": pair["target"]["sha256"], "target_text": pair["target_text"],
                        "reference_text": pair["target_text"]})
    return [{**entry, "model": name, "slot_id": entry["id"] + "--" + name}
            for name in cfg["scoring_models"] for entry in entries]


def all_endpoints(stage):
    rows, results, torn = [], [], []
    for branch in a.read(Path(stage) / "config.json")["branches"]:
        endpoints_, result, tails = endpoints(stage, branch["pair_id"], branch["method"])
        rows.extend(endpoints_)
        results.append(result)
        torn.extend(tails)
    return rows, results, torn


def close_interrupted(stage):
    assert_closed(stage)
    cfg = a.read(Path(stage) / "config.json")
    for branch in cfg["branches"]:
        for started in attempts(stage, branch["id"]):
            if (started.parent / "recovered_interruption.json").exists():
                continue
            result_path = started.parent / "result.json"
            info = a.read(started)
            output = Path(info["job_output"])
            hardware_failure = a18.post_work_hardware_failure(output, info["job_id"])
            previous_result = a.read(result_path) if result_path.exists() else None
            if previous_result and previous_result["status"] != "infra_unknown" and not hardware_failure:
                continue
            job = a.read(output / "job.json")
            external = a.read(output / "external_time.json")
            if job["job_id"] != info["job_id"] or external["job_id"] != info["job_id"]:
                raise ValueError("closed guard does not bind the interrupted attempt")
            charged = info["previous_charged_seconds"] + job_cost(output)
            status, reason = "infra_unknown", "external_interruption_same_checkpoint_resume_only"
            if charged >= cfg["trajectory_budget_seconds"] and external["status"] == "external_hard_limit":
                status, reason = "complete", "registered_external_cap_exhausted"
            failure_path = started.parent / "failure.json"
            if failure_path.exists() and a.read(failure_path).get("known_algorithm_failure"):
                status, reason = "failed", "durable_known_algorithm_failure_no_retry"
            remaining = cfg["trajectory_budget_seconds"] - charged
            if status == "infra_unknown" and _formal_generation(cfg) and remaining <= MINIMUM_ALLOCATION_SECONDS:
                reason = "remaining_below_engine_minimum_allocation"
            if hardware_failure:
                status, reason = "infra_unknown", a18.HARDWARE_VALIDATION_FAILURE_REASON
            a.write(started.parent / "recovered_interruption.json", {"status": status, "reason": reason,
                    "cumulative_seconds": charged, "remaining_trajectory_seconds": remaining,
                    "infrastructure_reason": previous_result.get("reason") if previous_result else "external_interruption_without_result",
                    "post_work_hardware_check_failed": bool(hardware_failure),
                    "hardware_validation_failure": hardware_failure,
                    "same_state_resume_only": True, "no_extra_budget": True})


def seal(stage, *, seal_unknown=False):
    stage = Path(stage)
    assert_closed(stage)
    destination = stage / "generation/candidate_seal.json"
    if destination.exists():
        a.verify_hashes(stage, a.read(destination)["files"])
        return destination
    close_interrupted(stage)
    rows, results, _ = all_endpoints(stage)
    if not seal_unknown and any(result["status"] == "infra_unknown" for result in results):
        raise ValueError("all registered outcomes must finish or be explicitly sealed unknown")
    slots = make_score_slots(stage, rows)
    manifest = a.read(stage / "frozen_manifest.json")
    expected = manifest["expected_candidate_slots"] + manifest["expected_clean_source_slots"] + manifest["expected_clean_target_slots"]
    if len(slots) != expected or len({slot["slot_id"] for slot in slots}) != expected:
        raise ValueError("registered candidate/control slots are incomplete or duplicated")
    a.write(stage / "generation/endpoint_manifest.json", {"rows": rows, "planned_primary_cells": len(results)})
    a.write(stage / "generation/score_slots.json", {"rows": slots, "planned_slots": expected,
             "candidate_slots": manifest["expected_candidate_slots"], "clean_source_slots": manifest["expected_clean_source_slots"],
             "unique_clean_target_slots": manifest["expected_clean_target_slots"], "auxiliary_score_slots": 0})
    files = {str(p.relative_to(stage)): a.digest(p) for p in (stage / "generation").rglob("*") if p.is_file()}
    a.write(destination, {"schema": 1, "files": files, "input_seal_sha256": a.digest(stage / "input_seal.json"),
                        "all_registered_outcomes_including_failed_and_unknown": True, "planned_outcomes": len(results),
                        "planned_slots": expected, "sealed_before_any_decode": True, "unknowns_explicitly_closed": seal_unknown})
    return destination


def recover(stage):
    stage = Path(stage)
    assert_closed(stage)
    if not (stage / "generation/candidate_seal.json").exists():
        close_interrupted(stage)
    else:
        a.verify_hashes(stage, a.read(stage / "generation/candidate_seal.json")["files"])
    endpoints_, results, torn = all_endpoints(stage)
    slots = make_score_slots(stage, endpoints_)
    raw, tails = a18.score_attempt_rows(stage)
    starts = []
    for path in sorted((stage / "scoring/attempts").glob("*/query_starts.jsonl")):
        current, tail = a.ledger(path)
        starts.extend(current)
        if tail:
            torn.append(tail)
    rows = a.score_summary(slots, raw)
    index = 1
    while (stage / f"scoring/recovery-{index:03d}.json").exists():
        index += 1
    destination = stage / f"scoring/recovery-{index:03d}.json"
    a.write(destination, {"schema": 1, "rows": rows, "planned_slots": len(slots), "endpoints": endpoints_,
                         "trajectory_results": results, "counts": dict(Counter(row["status"] for row in rows)),
                         "actual_decode_attempts": len(starts), "actual_victim_queries": sum(row["victim_queries"] for row in starts),
                         "actual_proxy_decode_queries": sum(row["proxy_decode_queries"] for row in starts),
                         "torn_rows_preserved": torn + tails, "cost": costs(stage),
                         "candidate_seal_sha256": a.digest(stage / "generation/candidate_seal.json") if (stage / "generation/candidate_seal.json").exists() else None,
                         "input_seal_sha256": a.digest(stage / "input_seal.json"), "complete_scores_preserved": True})
    return destination
