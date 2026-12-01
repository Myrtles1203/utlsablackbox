"""Portable engine glue.

The exported engine talks to the local ``utlsa_core`` API only.  It deliberately
does not import modules by mutating the old reproduction's absolute-import
namespace; this keeps an installed export safe to use beside the reproduction.
"""
from __future__ import annotations

from dataclasses import asdict
import importlib
import os
from pathlib import Path
import re

# Match logical CUDA ordinals to nvidia-smi's PCI ordering on the new server.
# An explicit operator setting is retained and recorded in the native seal.
os.environ.setdefault("CUDA_DEVICE_ORDER", "PCI_BUS_ID")

from utlsa_core import artifacts as a
from utlsa_core import runner_helpers as a18

HERE = Path(__file__).resolve().parent
EXPORT_ROOT = HERE.parent
ROOT = Path(os.environ.get("UTLSA_EXPORT_ROOT", str(EXPORT_ROOT))).expanduser().resolve()
METHODS = ("utlsa", "rge", "dgwe", "ce_sum", "full_frame")
LOSSES = ("utlsa", "ce_sum", "full_frame")
VERSION = "portable8gpu-time1500-v1"


def run_root(work_dir=None):
    """Return the shared run tree, creating no files until a command writes."""
    base = Path(work_dir or os.environ.get("UTLSA_WORK_DIR", ROOT)).expanduser().resolve()
    return base / "runs"


def owned(path, *, root=None):
    """Resolve a path and reject traversal outside an explicit work root."""
    value = Path(path).expanduser().resolve()
    if root is not None:
        boundary = Path(root).expanduser().resolve()
        if value != boundary and not value.is_relative_to(boundary):
            raise ValueError(f"path escapes work root: {value}")
    return value


def safe_id(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", value):
        raise ValueError(f"unsafe identifier: {value!r}")
    return value


def backend_for(method):
    if method not in METHODS:
        raise ValueError("unregistered method")
    module_name = "utlsa_core.backend" if method in ("utlsa", "rge", "dgwe") else "utlsa_core.loss_backend"
    return importlib.import_module(module_name)


def ensemble_classes():
    try:
        module = importlib.import_module("utlsa_core.rge_adapter")
        return module.EnsembleConfig, module.RGEAdapter, module.DGWEAdapter
    except (ImportError, AttributeError):
        backend = importlib.import_module("utlsa_core.backend")
        if hasattr(backend, "adapter_classes"):
            return backend.adapter_classes()
        raise


def adapter_config(cfg, method):
    return {**cfg, "seed": 1 if method in LOSSES else 0,
            "utlsa_step_size": cfg["learning_rates"][method]}


def make_adapter(backend, method, source, state, cfg):
    selected = adapter_config(cfg, method)
    if method in LOSSES:
        constructor = backend.UTLSAAdapter if method == "utlsa" else backend.LossAdapter
        adapter = (constructor(source, state["delta"], selected) if method == "utlsa" else
                   constructor(method, source, state["delta"], selected))
    else:
        EnsembleConfig, RGEAdapter, DGWEAdapter = ensemble_classes()
        params = {**asdict(EnsembleConfig(epsilon=cfg["epsilon"])),
                  "learning_rate": cfg["learning_rates"][method]}
        adapter = {"rge": RGEAdapter, "dgwe": DGWEAdapter}[method](
            source, config=EnsembleConfig(**params), seed=0, names=tuple(cfg["surrogates"]))
    adapter.load_state_dict(state)
    if method in LOSSES and hasattr(adapter, "optimizer"):
        if any(group["lr"] != selected["utlsa_step_size"] for group in adapter.optimizer.param_groups):
            raise ValueError("saved optimizer LR differs from the registered method LR")
    return adapter


def fresh_adapter(backend, method, source, cfg, projected_delta=None):
    selected = adapter_config(cfg, method)
    if method in LOSSES:
        if projected_delta is None or source.shape != projected_delta.shape:
            raise ValueError("loss methods require the shared projected CPU draw")
        constructor = backend.UTLSAAdapter if method == "utlsa" else backend.LossAdapter
        adapter = (constructor(source, projected_delta, selected) if method == "utlsa" else
                   constructor(method, source, projected_delta, selected))
        if adapter.steps or (getattr(adapter, "optimizer", None) is not None and adapter.optimizer.state):
            raise ValueError("fresh Adam must have step0 and no moments")
        return adapter
    EnsembleConfig, RGEAdapter, DGWEAdapter = ensemble_classes()
    params = {**asdict(EnsembleConfig(epsilon=cfg["epsilon"])),
              "learning_rate": cfg["learning_rates"][method]}
    return {"rge": RGEAdapter, "dgwe": DGWEAdapter}[method](
        source, config=EnsembleConfig(**params), seed=0, names=tuple(cfg["surrogates"]))


def plan(stage, pair_id, method):
    stage = Path(stage)
    cfg = a.read(stage / "config.json")
    branch = next((b for b in cfg["branches"] if b["pair_id"] == pair_id and b["method"] == method), None)
    if branch is None:
        raise ValueError("unregistered pair/method")
    pair = next(p for p in a.read(stage / "pairs.json")["pairs"] if p["id"] == pair_id)
    return branch, pair, cfg
