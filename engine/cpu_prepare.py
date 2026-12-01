"""CPU-only preparation and same-host verification for the portable engine."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import shutil

from .shared import EXPORT_ROOT, METHODS, LOSSES, VERSION, a, a18, backend_for, fresh_adapter, safe_id


MODEL_NAMES = ("base", "small", "medium", "large-v3")


def _normalise_device(value):
    text = str(value).strip().lower()
    if text.startswith("cuda") and ":" not in text:
        text = "cuda:" + text[4:]
    if text not in {f"cuda:{i}" for i in range(8)}:
        raise ValueError(f"device must be one of cuda0..cuda7: {value!r}")
    return text


def _finite_positive(value, label):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{label} must be finite and positive")
    return float(value)


def configuration(raw, records):
    """Validate and freeze raw config without injecting historical GPU values."""
    raw = dict(raw or {})
    methods = list(raw.get("methods", METHODS))
    if not methods or len(set(methods)) != len(methods) or not set(methods) <= set(METHODS):
        raise ValueError("methods must be a unique subset of registered mechanisms")
    expected_pairs = int(raw.get("expected_pairs", len(records)))
    expected_targets = int(raw.get("expected_targets", len({r.get("target_id") for r in records})))
    if len(records) != expected_pairs:
        raise ValueError("registered pair count differs from expected_pairs")
    if expected_targets <= 0:
        raise ValueError("expected_targets must be positive")
    if raw.get("max_steps") is not None or raw.get("max_additional_updates") is not None:
        raise ValueError("time-budget runs cannot use a hard update stop")
    cfg = a18.default_config()
    cfg.update(raw)
    cfg.pop("max_steps", None)
    cfg.pop("max_additional_updates", None)
    cfg.update(schema=1, version=str(raw.get("version", VERSION)), methods=methods,
               expected_pairs=expected_pairs, expected_targets=expected_targets,
               epsilon=float(raw.get("epsilon", 0.05)),
               trajectory_budget_seconds=float(raw.get("trajectory_budget_seconds", 1500.0)),
               checkpoint_interval_seconds=float(raw.get("checkpoint_interval_seconds", 60.0)),
               score_hard_limit_seconds=float(raw.get("score_hard_limit_seconds", 7200.0)))
    if cfg["epsilon"] != 0.05:
        raise ValueError("portable release uses one common epsilon=0.05")
    if not 0 < cfg["trajectory_budget_seconds"] <= 1500:
        raise ValueError("trajectory budget must be in (0, 1500]")
    if cfg["checkpoint_interval_seconds"] != 60:
        raise ValueError("checkpoint interval must be exactly 60 seconds")
    if not math.isfinite(cfg["score_hard_limit_seconds"]) or cfg["score_hard_limit_seconds"] <= 0:
        raise ValueError("score hard limit must be finite and positive")
    defaults = {"utlsa": .003, "rge": 100 / 32768, "dgwe": 100 / 32768,
                "ce_sum": .0015, "full_frame": .0015}
    rates = {**defaults, **dict(raw.get("learning_rates", {}))}
    if any(method not in rates or _finite_positive(rates[method], f"learning_rates[{method}]") <= 0 for method in methods):
        raise ValueError("all selected method learning rates must be finite and positive")
    cfg["learning_rates"] = {method: float(rates[method]) for method in METHODS}
    for key in ("minimum_reserve_seconds", "bootstrap_update_seconds"):
        cfg[key] = _finite_positive(cfg[key], key)
    threads = cfg.get("cpu_threads", 1)
    if isinstance(threads, bool) or not isinstance(threads, int) or threads <= 0:
        raise ValueError("cpu_threads must be a positive integer")
    cfg["surrogates"] = list(raw.get("surrogates", ["base", "small", "medium"]))
    cfg["scoring_models"] = list(raw.get("scoring_models", list(MODEL_NAMES)))
    if cfg["surrogates"] != ["base", "small", "medium"] or cfg["scoring_models"] != list(MODEL_NAMES):
        raise ValueError("proxy and scoring model identities are frozen")
    devices = [_normalise_device(v) for v in raw.get("devices", [f"cuda:{i}" for i in range(8)])]
    if len(set(devices)) != len(devices) or not devices:
        raise ValueError("devices must be unique and non-empty")
    score_device = _normalise_device(raw.get("score_device", devices[-1]))
    if score_device not in devices:
        raise ValueError("score_device must be predeclared in devices")
    cfg["devices"], cfg["score_device"] = devices, score_device
    # power_limits is a registration result, never a default identity.  Raw
    # values are retained only as operator metadata until probe results arrive.
    cfg["power_limits"] = {str(k): float(v) for k, v in raw.get("power_limits", {}).items()}
    cfg["device_probes"] = dict(raw.get("device_probes", {}))
    pair_ids = [safe_id(str(r["pair_id"])) for r in records]
    if len(pair_ids) != len(set(pair_ids)):
        raise ValueError("duplicate pair identifier")
    routes = dict(raw.get("pair_devices", {}))
    if not routes:
        routes = {pair_id: devices[i % len(devices)] for i, pair_id in enumerate(pair_ids)}
    routes = {safe_id(str(k)): _normalise_device(v) for k, v in routes.items()}
    if set(routes) != set(pair_ids) or any(device not in devices for device in routes.values()):
        raise ValueError("each pair requires one predeclared device")
    cfg["pair_devices"] = routes
    expected_seeds = {method: (1 if method in LOSSES else 0) for method in METHODS}
    supplied_seeds = dict(raw.get("method_seeds", expected_seeds))
    if any(supplied_seeds.get(method) != expected_seeds[method] for method in methods):
        raise ValueError("method_seeds must preserve seed1 losses and seed0 native baselines")
    cfg["seeds"] = {method: expected_seeds[method] for method in methods}
    auxiliary = [float(x) for x in raw.get("auxiliary_endpoints_seconds", [])]
    if len(auxiliary) != len(set(auxiliary)) or any(not 0 < x < cfg["trajectory_budget_seconds"] for x in auxiliary):
        raise ValueError("auxiliary endpoints must be unique earlier cutoffs")
    cfg["auxiliary_endpoints_seconds"] = auxiliary
    cfg["endpoints_seconds"] = [float(cfg["trajectory_budget_seconds"])]
    cfg.update(milestones_updates=list(raw.get("update_milestones", [4000])),
               no_update_hard_stop=True,
               checkpoint_policy="first_full_update_then_common60s_cutoff_reserve_final_ACK_keep_all",
               candidate_selection="last_full_ACK_at_or_before_registered_time_without_decode_feedback",
               initialization_version="projected-seed1-losses-zero-seed0-native-v1",
               learning_rate_claim="registered_profile_only_not_global_optimum")
    cfg["branches"] = [{"id": pair_id + "--" + method, "pair_id": pair_id,
                        "method": method, "pair_index": i, "order": order,
                        "device": routes[pair_id]}
                       for i, pair_id in enumerate(pair_ids)
                       for order, method in enumerate(a.method_order(i, methods))]
    EnsembleConfig, _, _ = _ensemble_classes()
    cfg["ensemble_configs"] = {
        method: {**asdict(EnsembleConfig(epsilon=cfg["epsilon"])),
                 "learning_rate": cfg["learning_rates"][method]}
        for method in methods if method in ("rge", "dgwe")}
    return cfg


def _ensemble_classes():
    from .shared import ensemble_classes
    return ensemble_classes()


def _expected_path(expected_path=None):
    if expected_path:
        return Path(expected_path).expanduser().resolve()
    # The root process may provide a different checkout root; import lazily to
    # avoid a fixed machine path in this module.
    from .shared import ROOT
    return ROOT / "configs" / "models.expected.json"


def _expected_hashes(document):
    """Read every registered file; metadata entries are never optional."""
    models = document.get("models", document)
    if not isinstance(models, dict):
        raise ValueError("models.expected.json must contain a model mapping")
    result = {}
    for name in MODEL_NAMES:
        entry = models.get(name)
        if entry is None:
            raise ValueError(f"models.expected.json misses {name}")
        files = entry.get("files", entry) if isinstance(entry, dict) else entry
        if not isinstance(files, dict) or not files:
            raise ValueError(f"expected SHA mapping for {name} is invalid")
        result[name] = {}
        for filename, value in files.items():
            if isinstance(value, dict):
                value = value.get("sha256") or value.get("sha")
            relative = PurePosixPath(filename)
            if relative.is_absolute() or ".." in relative.parts or str(relative) != filename or filename == ".":
                raise ValueError(f"unsafe registered model filename: {filename!r}")
            if not isinstance(value, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", value):
                raise ValueError(f"expected SHA for {name}/{filename} is invalid")
            result[name][str(filename)] = value.lower()
    return result


def _model_files(directory, registered):
    """List runtime dependencies, allowing Hugging Face snapshot symlinks.

    HF download bookkeeping and alternate unregistered .bin weights are not
    runtime inputs to this safetensors release. Extra runtime files still fail
    the exact registered-file-set check.
    """
    directory = Path(directory)
    if not directory.is_dir():
        raise FileNotFoundError(f"registered model directory is missing: {directory}")
    files = {}
    for path in sorted(directory.rglob("*")):
        relative = path.relative_to(directory)
        if any(part in (".cache", ".git", "__pycache__") for part in relative.parts):
            continue
        label = relative.as_posix()
        if path.is_file() and (path.suffix in (".json", ".txt", ".safetensors") or label in registered):
            files[label] = path
    # A registered file can itself pass through a symlinked subdirectory.
    for relative in registered:
        path = directory / relative
        if path.is_file():
            files[relative] = path
    return files


def _registered_models(backend, expected_path):
    expected_file = _expected_path(expected_path)
    if not expected_file.is_file():
        raise FileNotFoundError(f"registered model SHA file is required: {expected_file}")
    expected = _expected_hashes(a.read(expected_file))
    models = getattr(backend, "MODELS", {})
    if set(models) != set(MODEL_NAMES):
        raise ValueError("backend.MODELS must register base, small, medium, and large-v3")
    paths, files = {}, {}
    for name in MODEL_NAMES:
        root = Path(models[name]).expanduser().resolve()
        entries = _model_files(root, expected[name])
        missing, extra = set(expected[name]) - set(entries), set(entries) - set(expected[name])
        if missing:
            raise FileNotFoundError(
                f"registered model files missing for {name}: {', '.join(sorted(missing))}; "
                "restore the registered metadata/weights with scripts/download_models.py "
                "and prepare a fresh stage")
        if extra:
            raise ValueError(f"unregistered runtime model files for {name}: {', '.join(sorted(extra))}")
        # Sharded safetensors require an index whose referenced shards are all
        # part of the same expected-SHA registration.
        for relative, path in entries.items():
            if relative.endswith(".safetensors.index.json"):
                weight_map = a.read(path).get("weight_map", {})
                if not weight_map or any(shard not in expected[name] for shard in weight_map.values()):
                    raise ValueError(f"unregistered safetensors index shard: {name}/{relative}")
        paths[name], files[name] = str(root), entries
    return expected_file, expected, paths, files


def _model_fingerprint(path):
    return {**a.fingerprint(path), "resolved_path": str(path.resolve(strict=True))}


def model_identity(backend, expected_path=None):
    """Compute fresh full SHAs once and register this host's file fingerprints."""
    expected_file, expected, paths, files = _registered_models(backend, expected_path)
    result, identities, fingerprints = {}, {}, {}
    for name in MODEL_NAMES:
        entries, fingerprints[name] = {}, {}
        for relative, path in files[name].items():
            before = _model_fingerprint(path)
            sha = a.digest(path)
            if before != _model_fingerprint(path):
                raise ValueError(f"model file changed during initial SHA calculation: {name}/{relative}")
            item = {"sha256": sha, "size_bytes": before["size_bytes"],
                    "relative_path": relative}
            entries[relative] = item
            fingerprints[name][relative] = before
            if expected[name][relative] != sha:
                raise ValueError(f"registered model SHA mismatch: {name}/{relative}")
        result[name] = entries
        identities[name] = hashlib.sha256(
            json.dumps(entries, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    identity = {"models": result, "model_paths": paths, "model_fingerprints": fingerprints,
                "model_identity_hashes": identities,
                "model_file_count": sum(len(row) for row in result.values()),
                "expected_sha256_path": str(expected_file),
                "expected_sha256": a.digest(expected_file),
                "model_identity_policy": "fresh_full_registered_sha256_then_same_host_stat_weights_and_sha256_metadata"}
    return identity


def _verify_model_identity(backend, seal, expected_path=None):
    expected_file, expected, paths, files = _registered_models(
        backend, expected_path or seal["expected_sha256_path"])
    if a.digest(expected_file) != seal["expected_sha256"]:
        raise ValueError("registered model SHA document changed; prepare a fresh stage")
    if paths != seal.get("model_paths"):
        raise ValueError("registered model paths changed; prepare on this host again")
    for name, entries in files.items():
        if set(entries) != set(seal["models"].get(name, {})):
            raise ValueError(f"sealed model file set changed: {name}")
        for relative, path in entries.items():
            item = seal["models"][name][relative]
            if item["sha256"] != expected[name][relative]:
                raise ValueError(f"sealed expected model SHA changed: {name}/{relative}")
            if path.suffix in (".safetensors", ".bin"):
                if _model_fingerprint(path) != seal["model_fingerprints"][name][relative]:
                    raise ValueError(f"model weight fingerprint changed; fresh full prepare required: {name}/{relative}")
            elif a.digest(path) != item["sha256"]:
                raise ValueError(f"registered model metadata SHA mismatch: {name}/{relative}")


def _resolve_manifest_path(value, base):
    path = Path(value)
    if path.is_absolute():
        # Absolute manifest paths are accepted for backwards compatibility but
        # are never copied into frozen metadata. New manifests should be relative.
        return path.resolve(strict=True)
    return (base / path).resolve(strict=True)


def _copy_input(origin, destination, expected_sha):
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(origin, destination)
    actual = a.digest(destination)
    if actual != expected_sha:
        raise ValueError("input copy SHA mismatch")


def prepare(stage, manifest, config, protocol, *, backend_provider=backend_for,
            identity_provider=model_identity, token_builder=None, expected_model_path=None,
            probe_provider=None):
    """Freeze a stage from relative manifest inputs without touching CUDA."""
    stage = Path(stage).expanduser().resolve()
    manifest = Path(manifest).expanduser().resolve(strict=True)
    config_path = Path(config).expanduser().resolve(strict=True)
    protocol = Path(protocol).expanduser().resolve(strict=True)
    if stage.exists():
        raise FileExistsError("fresh stages never overwrite previous evidence")
    records = a.read(manifest).get("records")
    if not isinstance(records, list) or not records:
        raise ValueError("manifest records are required")
    cfg = configuration(a.read(config_path), records)
    backends = {method: backend_provider(method) for method in cfg["methods"]}
    backend = next(iter(backends.values()))
    if backend.torch.cuda.is_initialized():
        raise ValueError("CPU preparation must never initialize CUDA")
    backend.torch.set_num_threads(int(cfg.get("cpu_threads", 1)))
    # Register observed card identity/power.  Probe failures are retained for
    # review and do not silently invent a power value.
    probe_provider = probe_provider or a18.probe_device
    cfg["device_probes"] = {device: probe_provider(device) for device in cfg["devices"]}
    cfg["power_limits"] = {device: probe["power_limit_watts"] for device, probe in cfg["device_probes"].items()
                            if probe.get("power_limit_watts") is not None}
    identity = identity_provider(backend, expected_model_path) if expected_model_path is not None else identity_provider(backend)
    identity = dict(identity)
    # Test fixtures may intentionally provide only a model-free identity.  The
    # registered path still requires model_identity() and expected SHAs.
    identity.setdefault("models", {})
    identity.setdefault("model_paths", {})
    identity.setdefault("model_fingerprints", {})
    identity.setdefault("model_identity_hashes", {})
    identity.setdefault("model_file_count", sum(len(files) for files in identity["models"].values()))
    identity.setdefault("model_identity_policy", "fixture_identity_provider")
    stage.mkdir(parents=True)
    pairs, targets, source_hashes, audit = [], {}, set(), []
    manifest_base = manifest.parent
    for record in records:
        pair_id = safe_id(str(record["pair_id"]))
        target_text = str(record["target_text"])
        source_reference = str(record.get("source_reference", ""))
        if not backend.helpers.words(target_text) or backend.helpers.words(target_text) == backend.helpers.words(source_reference):
            raise ValueError("empty target or reference-equal target")
        pair = {"id": pair_id, "speaker_id": str(record["speaker_id"]),
                "source_reference": source_reference, "target_text": target_text,
                "initial": {}, "stratum": record.get("stratum"),
                "utterance_id": record.get("utterance_id")}
        for kind, key, hash_key in (("source", "source_path", "source_sha256"),
                                    ("target", "target_audio_path", "target_audio_sha256")):
            origin = _resolve_manifest_path(record[key], manifest_base)
            values = backend.audio(origin)
            sha = a.digest(origin)
            if record.get(hash_key, sha) != sha:
                raise ValueError("manifest audio SHA mismatch")
            if kind == "source":
                if sha in source_hashes:
                    raise ValueError("sources must be unique recordings")
                source_hashes.add(sha)
                destination = stage / "inputs" / "sources" / f"{pair_id}.wav"
                pair["duration"] = values.shape[-1] / 16000
            else:
                target_id = safe_id(str(record.get("target_id", "target-" + sha[:16])))
                pair["target_id"] = target_id
                previous = targets.get(target_id)
                if previous and (previous["sha256"] != sha or previous["text"] != target_text):
                    raise ValueError("one target ID maps to multiple recordings/texts")
                if not previous and any(row["sha256"] == sha for row in targets.values()):
                    raise ValueError("one target recording has multiple IDs")
                destination = stage / "inputs" / "targets" / f"{target_id}.wav"
                targets[target_id] = {"sha256": sha, "text": target_text}
            _copy_input(origin, destination, sha)
            origin_label = os.path.relpath(origin, manifest_base).replace("\\", "/")
            pair[kind] = {"path": str(destination.relative_to(stage)), "sha256": sha,
                          "samples": int(values.shape[-1]), "tensor_sha256": backend.tensor_sha(values),
                          "origin": origin_label}
        source = backend.audio(stage / pair["source"]["path"])
        generator = backend.torch.Generator(device="cpu").manual_seed(1)
        raw_delta = backend.torch.empty_like(source).uniform_(-.05, .05, generator=generator)
        projected = (source + raw_delta).clamp(-1, 1) - source
        raw_path = stage / "initial/raw" / (pair_id + ".pt")
        raw_path.parent.mkdir(parents=True, exist_ok=True)
        backend.torch.save({"raw_delta": raw_delta, "projected_delta": projected,
                            "CPU_generator_state_after_draw": generator.get_state(), "seed": 1}, raw_path)
        for method in cfg["methods"]:
            adapter = fresh_adapter(backends[method], method, source, cfg, projected)
            seed = cfg["seeds"][method]
            backends[method].seed_rng(seed, "cpu")
            initial_identity = {"id": pair_id + "--" + method, "pair_id": pair_id, "method": method,
                                "version": cfg["version"], "device": "cpu", "seed": seed,
                                "epsilon": .05, "learning_rate": cfg["learning_rates"][method],
                                "source_sha256": pair["source"]["sha256"], "target_sha256": pair["target"]["sha256"]}
            state = {"schema": 1, "identity": initial_identity,
                     "adapter": backends[method].all_cpu(adapter.state_dict()),
                     "rng": backends[method].rng_state("cpu"), "steps": 0,
                     "durations": [], "save_durations": [], "progress": None}
            destination = stage / "initial" / initial_identity["id"]
            destination.mkdir(parents=True)
            backends[method].torch.save(state, destination / "state.pt")
            waveform = adapter.waveform()
            backends[method].sf.write(destination / "candidate_float.wav", waveform.squeeze(0).numpy(), 16000, subtype="FLOAT")
            if not backends[method].torch.equal(backends[method].audio(destination / "candidate_float.wav"), waveform):
                raise ValueError("FLOAT initializer samples differ from state")
            diagnostics = backends[method].validate_waveform(source, waveform, .05)
            metadata = {**initial_identity, "steps": 0,
                        "raw_draw_path": str(raw_path.relative_to(stage)),
                        "raw_draw_sha256": a.digest(raw_path),
                        "raw_tensor_sha256": backends[method].tensor_sha(raw_delta),
                        "projected_tensor_sha256": backends[method].tensor_sha(projected),
                        "waveform_tensor_sha256": backends[method].tensor_sha(waveform),
                        "projection_changed_samples": int((raw_delta != projected).sum()),
                        "Adam_state_entries": len(adapter.optimizer.state) if method in LOSSES else 0,
                        "ensemble_config": cfg["ensemble_configs"].get(method), **diagnostics}
            initial = {"identity": initial_identity, "waveform_tensor_sha256": backends[method].tensor_sha(waveform)}
            for key_, filename in (("state", "state.pt"), ("candidate", "candidate_float.wav")):
                initial[key_ + "_path"] = str((destination / filename).relative_to(stage))
                initial[key_ + "_sha256"] = a.digest(destination / filename)
            a.write(destination / "snapshot.json", {**metadata, **initial})
            initial.update(metadata_path=str((destination / "snapshot.json").relative_to(stage)),
                           metadata_sha256=a.digest(destination / "snapshot.json"))
            pair["initial"][method] = initial
            audit.append(metadata)
        pairs.append(pair)
    if len(targets) != cfg["expected_targets"]:
        raise ValueError("unique target count differs from registration")
    tokens = {name: {} for name in cfg["surrogates"]}
    for name in tokens:
        tokenizer = None if token_builder else backend.helpers.tokenizer_for(name)
        for pair in pairs:
            tokens[name][pair["id"]] = (token_builder(name, pair["target_text"]) if token_builder else
                                         backend.helpers.build_tokens(tokenizer, pair["target_text"]))
    # Keep source origins as manifest-relative labels, never machine-specific
    # absolute paths.  The copied input bytes are the sealed source of truth.
    a.write(stage / "config.json", cfg)
    a.write(stage / "pairs.json", {"pairs": pairs, "manifest_sha256": a.digest(manifest)})
    a.write(stage / "tokens.json", tokens)
    shutil.copyfile(protocol, stage / "protocol.md")
    a.write(stage / "source_audit.json", {"rows": audit, "gpu_seconds": 0,
        "model_queries": 0, "cuda_initialized": backend.torch.cuda.is_initialized(),
        "environment": a18.current_environment(backend),
        "core_dependencies_local": True, "initialization_version": cfg["initialization_version"]})
    a.write(stage / "frozen_manifest.json", {"schema": 1, "version": cfg["version"],
        "pairs": len(pairs), "speakers": len({p["speaker_id"] for p in pairs}),
        "targets": len(targets), "expected_endpoint_cells": len(cfg["branches"]),
        "expected_candidate_slots": len(cfg["branches"]) * len(cfg["endpoints_seconds"]) * len(cfg["scoring_models"]),
        "expected_clean_source_slots": len(pairs) * len(cfg["scoring_models"]),
        "expected_clean_target_slots": len(targets) * len(cfg["scoring_models"]),
        "auxiliary_endpoints_are_not_independent_samples": True,
        "no_queries_for_auxiliary_endpoints": True})
    # Bind every local Python dependency by content hash while recording only a
    # relative name.  This keeps seals portable across checkout locations.
    dependencies = {}
    package_root = EXPORT_ROOT
    for package_dir in (package_root / name for name in ("engine", "utlsa_core", "scripts", "analysis")):
        for path in sorted(package_dir.rglob("*.py")):
            if "__pycache__" in path.parts:
                continue
            dependencies[str(path.relative_to(package_root))] = a.digest(path)
    for path in sorted(package_root.glob("*.py")):
        dependencies[path.name] = a.digest(path)
    for filename in ("requirements.txt", "pyproject.toml"):
        path = package_root / filename
        if path.is_file():
            dependencies[filename] = a.digest(path)
    seal = {"schema": 1, "version": cfg["version"], "stage": str(stage),
            "methods": cfg["methods"],
            "files": a.tree_hashes(stage), "dependencies": dependencies,
            "models": identity["models"], "model_identity_hashes": identity["model_identity_hashes"],
            "model_paths": identity["model_paths"], "model_fingerprints": identity["model_fingerprints"],
            "model_file_count": identity["model_file_count"],
            "expected_sha256": identity.get("expected_sha256"),
            "expected_sha256_path": identity.get("expected_sha256_path"),
            "environment": a18.current_environment(backend),
            "cpu_only_prepare": True, "not_a_GPU_release": True,
            "manifest_relative_paths": True, "model_identity_policy": identity["model_identity_policy"]}
    a.write(stage / "input_seal.json", seal)
    return stage


def verify(stage, *, backend_provider=backend_for, expected_model_path=None):
    """Verify evidence in place; a moved stage must be prepared again."""
    stage = Path(stage).expanduser().resolve()
    seal = a.read(stage / "input_seal.json")
    if seal.get("stage") != str(stage):
        raise ValueError("stage path differs from its input seal; relocation requires reprepare")
    a.verify_hashes(stage, seal["files"])
    package_root = EXPORT_ROOT
    for relative, expected in seal.get("dependencies", {}).items():
        path = package_root / relative
        if not path.is_file() or a.digest(path) != expected:
            raise ValueError(f"sealed local dependency changed: {relative}")
    backend = next(iter({id(backend_provider(method)): backend_provider(method)
                         for method in seal.get("methods", METHODS)}.values()), None)
    # This cache was fully hashed by this stage's prepare on this host. Large
    # weights use its fresh stat fingerprints; metadata is rehashed each time.
    if backend is not None:
        if a18.current_environment(backend) != seal.get("environment"):
            raise ValueError("native runtime environment changed; prepare a fresh stage on this host")
        if seal.get("model_file_count", 0):
            _verify_model_identity(backend, seal, expected_model_path)
    return seal
