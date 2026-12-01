"""Portable algorithm backend for the LibriSpeech100 five-method runner.

Only common Python/ML dependencies are imported here.  Whisper weights are
resolved from ``UTLSA_MODEL_CONFIG`` when a tokenizer or model is actually
requested; importing this module with no model map remains a CPU-only action.
"""

from __future__ import annotations

import os
import random
import sys
from typing import Mapping

import numpy as np
import torch

from . import encoder as _encoder
from . import update as a15
from .encoder import Objectives as _BaseObjectives
from .encoder import all_cpu, audio, metrics, tensor_sha
from .update import update

try:
    import soundfile as sf
except Exception as error:  # pragma: no cover - soundfile is a runtime dependency
    sf = None

# The old implementation was explicitly offline.  These flags prevent an
# accidental network request when a released worker resolves a local model.
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("TRANSFORMERS_OFFLINE", "1")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")
sys.dont_write_bytecode = True


MODELS = _encoder.MODELS


class _Helpers:
    """Compatibility facade for the historical ``backend.helpers`` API.

    ``MODELS`` is read from the backend module at call time so tests and a
    worker may inject a fake local model map without touching this package's
    globals or reloading imported modules.
    """

    transformers = _encoder.transformers
    torchaudio = _encoder.torchaudio
    WhisperFeatureExtractor = _encoder.WhisperFeatureExtractor
    WhisperForConditionalGeneration = _encoder.WhisperForConditionalGeneration
    WhisperModel = _encoder.WhisperModel
    WhisperProcessor = _encoder.WhisperProcessor
    WhisperTokenizer = _encoder.WhisperTokenizer
    Objectives = _encoder.Objectives
    EncoderSurrogate = _encoder.EncoderSurrogate
    SharedProxy = _encoder.SharedProxy
    words = staticmethod(_encoder.words)
    distance = staticmethod(_encoder.distance)
    metrics = staticmethod(_encoder.metrics)
    build_tokens = staticmethod(_encoder.build_tokens)
    audio = staticmethod(_encoder.audio)
    tensor_sha = staticmethod(_encoder.tensor_sha)
    all_cpu = staticmethod(_encoder.all_cpu)
    decode = staticmethod(_encoder.decode)

    @property
    def MODELS(self):
        return MODELS

    def model_path(self, name):
        return _encoder.model_path(name, MODELS)

    def tokenizer_for(self, name):
        return _encoder.tokenizer_for(name, MODELS)

    def load_models(self, names, device, output=None):
        return _encoder.load_models(names, device, output, model_paths=MODELS)


helpers = _Helpers()


def rng_state(device):
    """Capture all process RNG streams needed by the loss methods."""

    return {
        "torch_cpu": torch.get_rng_state(),
        "python": random.getstate(),
        "numpy": np.random.get_state(),
        "torch_cuda": torch.cuda.get_rng_state(device) if str(device).startswith("cuda") else None,
    }


def restore_rng(state, device):
    random.setstate(state["python"])
    np.random.set_state(state["numpy"])
    torch.set_rng_state(state["torch_cpu"])
    if state["torch_cuda"] is not None:
        torch.cuda.set_rng_state(state["torch_cuda"], device)


def seed_rng(seed, device):
    random.seed(seed)
    np.random.seed(seed)
    torch.random.default_generator.manual_seed(seed)
    if str(device).startswith("cuda"):
        torch.cuda.manual_seed(seed)


def adapter_classes():
    """Return the portable ensemble classes without mutating ``sys.path``."""

    from .rge_adapter import EnsembleConfig, RGEAdapter, DGWEAdapter

    return EnsembleConfig, RGEAdapter, DGWEAdapter


def synchronize(device):
    if str(device).startswith("cuda"):
        torch.cuda.synchronize(device)


def validate_waveform(source: torch.Tensor, candidate: torch.Tensor, epsilon: float) -> dict:
    if source.shape != candidate.shape or not torch.isfinite(candidate).all():
        raise ValueError("Invalid candidate shape/values")
    perturbation = candidate - source
    linf = perturbation.abs().max().item()
    if linf > epsilon + 1e-7 or candidate.abs().max().item() > 1:
        raise ValueError("Candidate violates registered waveform bounds")
    snr = (
        10
        * torch.log10(
            source.square().sum().clamp_min(1e-30)
            / perturbation.square().sum().clamp_min(1e-30)
        )
    ).item()
    return {
        "linf": linf,
        "snr_db": snr,
        "perturbation_rms": perturbation.square().mean().sqrt().item(),
    }


class Objectives(_BaseObjectives):
    """Instrumented objectives used by the runner while preserving A10 math."""

    def __init__(self, models, device, tokens, record, clock, *, minimum_reserve=5.0):
        super().__init__(models, device)
        self.frozen_tokens = tokens
        self.record = record
        self.clock = clock
        self.minimum_reserve = minimum_reserve

    def setup(self, method, target, pair_id):
        if method == "utlsa":
            for name, proxy in self.proxies.items():
                self.clock.check(self.minimum_reserve)
                self.record("target_encoder_forward_started", name)
                proxy.set_target(target, mask=True)
                self.record(
                    "target_encoder_forward_completed",
                    name,
                    valid_frames=proxy.valid_frames,
                    target_tensor_sha256=tensor_sha(proxy.target),
                )
        else:
            self.tokens = {name: {key: torch.tensor([self.frozen_tokens[name][pair_id][key]],
                dtype=torch.long, device=self.device) for key in ("decoder_input_ids", "labels")}
                for name in self.models}

    def loss(self, name, arm, waveform):
        self.clock.check(self.minimum_reserve)
        self.record("objective_forward_started", name, arm=arm)
        loss = super().loss(name, arm, waveform)
        self.record("objective_forward_completed", name, arm=arm)
        if loss.requires_grad:
            def backward(gradient):
                self.clock.check(self.minimum_reserve)
                self.record("objective_backward_started", name, arm=arm)
                return gradient

            loss.register_hook(backward)
        return loss


class UTLSAAdapter:
    """Projected Adam adapter for the target encoder objective."""

    def __init__(self, source: torch.Tensor, delta: torch.Tensor, config: Mapping):
        self.source = source
        self.delta = delta.to(source.device).clone().requires_grad_(True)
        self.optimizer = torch.optim.Adam([self.delta], lr=config["utlsa_step_size"])
        self.config = config
        self.steps, self.boosts = 0, 0
        self.last = None

    def step(self, objectives, *, smoke=False):
        self.last = a15.update(
            self.source,
            self.delta,
            self.optimizer,
            objectives,
            self.config,
            "masked_encoder",
            self.steps,
            smoke,
            self.boosts,
        )
        self.boosts = self.last["gradient_boosts"]
        self.steps += 1
        return self.last

    def waveform(self):
        return (self.source + self.delta).clamp(-1, 1).detach().clone()

    def state_dict(self):
        return {
            "method": "utlsa",
            "steps": self.steps,
            "delta": all_cpu(self.delta),
            "optimizer": all_cpu(self.optimizer.state_dict()),
            "gradient_boosts": self.boosts,
            "last_update": self.last,
        }

    def load_state_dict(self, state):
        if state["method"] != "utlsa" or state["delta"].shape != self.source.shape:
            raise ValueError("UTLSA state identity/shape mismatch")
        with torch.no_grad():
            self.delta.copy_(state["delta"].to(self.source.device))
        self.optimizer.load_state_dict(state["optimizer"])
        self.steps, self.boosts = state["steps"], state["gradient_boosts"]
        self.last = state["last_update"]


def make_adapter(method, source, initial, config):
    """Construct and restore one native adapter for compatibility callers."""

    if method == "utlsa":
        adapter = UTLSAAdapter(source, initial["delta"], config)
    elif method in ("rge", "dgwe"):
        EnsembleConfig, RGEAdapter, DGWEAdapter = adapter_classes()
        params = {"epsilon": config["epsilon"], "learning_rate": config.get(
            "learning_rates", {}
        ).get(method, config.get("learning_rate", 100 / 32768))}
        adapter = {"rge": RGEAdapter, "dgwe": DGWEAdapter}[method](
            source,
            config=EnsembleConfig(**params),
            seed=config.get("seed", 0),
            names=tuple(config.get("surrogates", ("base", "small", "medium"))),
        )
    else:
        raise ValueError(f"Unknown backend method: {method}")
    adapter.load_state_dict(initial)
    return adapter


__all__ = [
    "MODELS", "Objectives", "UTLSAAdapter", "a15", "adapter_classes", "all_cpu", "audio", "helpers",
    "metrics", "np", "restore_rng", "rng_state", "seed_rng", "sf", "synchronize",
    "tensor_sha", "torch", "update", "validate_waveform", "make_adapter",
]
