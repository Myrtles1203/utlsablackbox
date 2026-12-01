"""Offline RGE/DGWE strategies for a caller-owned, three-proxy CE objective.

This is the shared-Whisper adaptation documented in protocol.md, not an
operation-for-operation port of the authors' heterogeneous TensorFlow program.
Importing this module does not load models, access files/network, seed a global
RNG, change the environment, or initialize CUDA. The input tensor sets device.
"""

from __future__ import annotations

import copy
from dataclasses import asdict, dataclass
import math
import random
from typing import Callable, Mapping, Sequence

import torch


LossFunction = Callable[[str, torch.Tensor], torch.Tensor]
STATE_SCHEMA_VERSION = 1


@dataclass(frozen=True)
class EnsembleConfig:
    """Registered v1 defaults; benchmark overrides require a new protocol ID."""

    epsilon: float = 0.025
    samples_per_model: int = 5
    dropout_p: float = 0.5
    noise_amplitude: float = 4000.0 / 32768.0
    momentum: float = 1.0
    learning_rate: float = 100.0 / 32768.0
    beta1: float = 0.9
    beta2: float = 0.999
    adam_epsilon: float = 1e-8

    def __post_init__(self):
        for name, value in asdict(self).items():
            if not isinstance(value, (float, int)) or not math.isfinite(value):
                raise ValueError(f"Nonfinite or nonnumeric config value: {name}")
        if (type(self.samples_per_model) is not int or self.samples_per_model <= 0
                or not 0 <= self.dropout_p <= 1 or not 0 <= self.epsilon <= 2
                or self.noise_amplitude < 0 or self.momentum < 0
                or self.learning_rate <= 0 or self.adam_epsilon <= 0
                or not 0 <= self.beta1 < 1 or not 0 <= self.beta2 < 1):
            raise ValueError("Invalid smoothing, momentum, Adam, or projection config")


class AdapterStepError(RuntimeError):
    """A failed attempt with actual call counts; no candidate update committed."""

    def __init__(self, diagnostics):
        self.diagnostics = diagnostics
        super().__init__(diagnostics["error"])


def dgwe_weights(directions: Sequence[torch.Tensor]) -> torch.Tensor:
    """Return softmax(-L2(direction)) in float64, with sigma fixed to one.

    Subtracting the largest logit inside softmax prevents simultaneous exp
    underflow. A genuinely zero direction receives the source formula's norm-0
    weight; it is not discarded or assigned an arbitrary replacement gradient.
    """
    if not directions:
        raise ValueError("DGWE needs at least one direction")
    norms = torch.stack([torch.linalg.vector_norm(g.detach().to(torch.float64).reshape(-1))
                         for g in directions])
    if not bool(torch.isfinite(norms).all()):
        raise ValueError("Nonfinite DGWE direction norm")
    return torch.softmax(-norms, dim=0)


class _EnsembleAdapter:
    method: str
    version: str

    def __init__(self, source: torch.Tensor, *, config: EnsembleConfig | None = None,
                 seed: int, names: Sequence[str] = ("base", "small", "medium")):
        if (source.ndim != 2 or source.shape[0] != 1 or source.shape[-1] <= 0
                or source.dtype not in (torch.float32, torch.float64)):
            raise ValueError("Expected one floating-point waveform shaped [1, N]")
        if not bool(torch.isfinite(source).all()) or bool((source.abs() > 1).any()):
            raise ValueError("Source must be finite and within [-1, 1]")
        if len(names) != 3 or len(set(names)) != 3 or any(not isinstance(n, str) or not n for n in names):
            raise ValueError("The registered adaptation uses three distinct proxy names")
        self.names = tuple(names)
        self.config = config if config is not None else EnsembleConfig()
        if not isinstance(self.config, EnsembleConfig):
            raise TypeError("config must be EnsembleConfig")
        self.seed = int(seed)
        self.source = source.detach().clone()
        self.delta = torch.zeros_like(self.source)
        self.momenta = {name: torch.zeros_like(self.source) for name in self.names}
        self.adam_m = torch.zeros_like(self.source)
        self.adam_v = torch.zeros_like(self.source)
        self.steps = 0
        self.attempts = 0
        self.loss_calls = 0
        self.grad_calls = 0
        self.calls_by_proxy = {name: {"loss_calls": 0, "grad_calls": 0} for name in self.names}
        self.failed = False
        self.last_diagnostics = None
        # CPU sampling keeps the augmentation stream portable across devices.
        # Neither generator modifies torch/python's process-global RNG state.
        self._augmentation_rng = torch.Generator(device="cpu").manual_seed(self.seed)
        self._selection_rng = random.Random(self.seed)

    def waveform(self) -> torch.Tensor:
        """Last complete candidate, detached and independent of internal storage."""
        return (self.source + self.delta).clamp(-1, 1).detach().clone()

    def _augment(self, waveform: torch.Tensor) -> torch.Tensor:
        config = self.config
        mask = (torch.rand(waveform.shape, generator=self._augmentation_rng,
                           dtype=waveform.dtype, device="cpu") >= config.dropout_p)
        noise = torch.empty(waveform.shape, dtype=waveform.dtype, device="cpu").uniform_(
            -config.noise_amplitude, config.noise_amplitude, generator=self._augmentation_rng)
        # No inverse keep-probability scaling and no detach/straight-through
        # substitution: autograd must include the dropout mask in dL/d(delta).
        return waveform * mask.to(waveform.device) + noise.to(waveform.device)

    def _combine(self, momenta):
        if self.method == "rge":
            selected_index = self._selection_rng.randrange(len(self.names))
            weights = [float(i == selected_index) for i in range(len(self.names))]
            return momenta[self.names[selected_index]], weights, selected_index
        weights_tensor = dgwe_weights([momenta[name] for name in self.names])
        combined = torch.zeros_like(self.source)
        for weight, name in zip(weights_tensor, self.names):
            combined.add_(momenta[name] * weight.to(self.source.dtype))
        return combined, weights_tensor.cpu().tolist(), None

    def step(self, loss_fn: LossFunction) -> dict:
        """Commit one full 3-by-5 smoothing/momentum/ensemble/Adam iteration.

        ``loss_fn(name, waveform)`` must return a finite differentiable scalar
        targeted CE to MINIMIZE. The shared objective already multiplies CE by
        1000, so the adapter does not multiply it again. Only the waveform is
        differentiated; parameter ``.grad`` buffers are not written.

        Loss/backward invocations are counted when actually started. A failed
        attempt preserves the previous candidate/optimizer/momentum, records
        its consumed RNG/calls, raises AdapterStepError, and disallows retries.
        The caller owns time limits, atomic persistence and failure accounting.
        """
        if self.failed:
            raise RuntimeError("Adapter has failed; this protocol does not grant a numerical retry")
        self.attempts += 1
        counts = {name: {"loss_calls": 0, "grad_calls": 0} for name in self.names}
        values = {name: [] for name in self.names}
        sums = {name: torch.zeros_like(self.source) for name in self.names}
        diagnostics = {"method": self.version, "step": self.steps + 1,
                       "attempt": self.attempts, "completed": False, "updated": False}
        try:
            for _ in range(self.config.samples_per_model):
                for name in self.names:
                    leaf_delta = self.delta.detach().requires_grad_(True)
                    transformed = self._augment(self.source + leaf_delta)
                    counts[name]["loss_calls"] += 1
                    self.calls_by_proxy[name]["loss_calls"] += 1
                    self.loss_calls += 1
                    loss = loss_fn(name, transformed)
                    if not isinstance(loss, torch.Tensor) or loss.ndim != 0:
                        raise ValueError(f"{name}: objective must return a scalar Tensor")
                    if not bool(torch.isfinite(loss.detach())):
                        raise ValueError(f"{name}: nonfinite loss")
                    if not loss.requires_grad:
                        raise ValueError(f"{name}: loss is detached from the waveform")
                    values[name].append(float(loss.detach().item()))
                    counts[name]["grad_calls"] += 1
                    self.calls_by_proxy[name]["grad_calls"] += 1
                    self.grad_calls += 1
                    gradient, = torch.autograd.grad(loss, leaf_delta)
                    if not bool(torch.isfinite(gradient).all()):
                        raise ValueError(f"{name}: nonfinite waveform gradient")
                    sums[name].add_(gradient.detach())
                    # Avoid keeping the previous model's activation graph alive
                    # during the next forward (important for medium Whisper).
                    del loss, gradient, transformed, leaf_delta

            momenta, mean_abs, zero_grad = {}, {}, []
            for name in self.names:
                summed = sums[name].to(torch.float64)
                denominator = summed.abs().mean()
                if not bool(torch.isfinite(denominator)):
                    raise ValueError(f"{name}: nonfinite summed-gradient normalization")
                mean_abs[name] = float(denominator.item())
                if mean_abs[name] == 0:
                    normalized = torch.zeros_like(self.source)
                    zero_grad.append(name)
                else:
                    normalized = (summed / denominator).to(self.source.dtype)
                momenta[name] = self.config.momentum * self.momenta[name] + normalized
                if not bool(torch.isfinite(momenta[name]).all()):
                    raise ValueError(f"{name}: nonfinite proxy momentum")

            direction, weights, selected_index = self._combine(momenta)
            if not bool(torch.isfinite(direction).all()):
                raise ValueError("Nonfinite ensemble direction")
            # Shared sign-Adam descent. Explicit standard Adam state makes the
            # checkpoint portable and does not depend on optimizer pickles.
            with torch.no_grad():
                config = self.config
                signed = direction.sign()
                adam_m = config.beta1 * self.adam_m + (1 - config.beta1) * signed
                adam_v = config.beta2 * self.adam_v + (1 - config.beta2) * signed.square()
                t = self.steps + 1
                m_hat = adam_m / (1 - config.beta1 ** t)
                v_hat = adam_v / (1 - config.beta2 ** t)
                update = config.learning_rate * m_hat / (v_hat.sqrt() + config.adam_epsilon)
                lower = torch.maximum(torch.full_like(self.source, -config.epsilon), -1 - self.source)
                upper = torch.minimum(torch.full_like(self.source, config.epsilon), 1 - self.source)
                delta = torch.minimum(torch.maximum(self.delta - update, lower), upper)
                if not all(bool(torch.isfinite(x).all()) for x in (adam_m, adam_v, update, delta)):
                    raise ValueError("Nonfinite Adam update or candidate")
                actual_update = delta - self.delta
                candidate = (self.source + delta).clamp(-1, 1)
                losses = {name: sum(values[name]) / len(values[name]) for name in self.names}
                diagnostics.update({
                    "loss": sum(losses.values()), "losses": losses,
                    "loss_is_preupdate_smoothed": True,
                    "gradient_sum_mean_abs": mean_abs, "zero_gradient_proxies": zero_grad,
                    "momentum_l2": {name: float(torch.linalg.vector_norm(
                        momenta[name].to(torch.float64)).item()) for name in self.names},
                    "weights": dict(zip(self.names, weights)),
                    "selection_probabilities": ({name: 1 / len(self.names) for name in self.names}
                                                if self.method == "rge" else None),
                    "selected_index": selected_index,
                    "selected_name": self.names[selected_index] if selected_index is not None else None,
                    "direction_l2": float(torch.linalg.vector_norm(direction.to(torch.float64)).item()),
                    "adam_input_zero": not bool(signed.any()),
                    "update_linf": float(actual_update.abs().max().item()),
                    "linf": float((candidate - self.source).abs().max().item()),
                    "waveform_min": float(candidate.min().item()),
                    "waveform_max": float(candidate.max().item()),
                    "finite": True, "updated": bool(actual_update.any()), "completed": True,
                    "steps": t,
                })
                self.delta, self.momenta = delta.detach(), momenta
                self.adam_m, self.adam_v = adam_m.detach(), adam_v.detach()
                self.steps = t
        except Exception as error:
            self.failed = True
            diagnostics.update({"finite": False, "steps": self.steps,
                                "error_type": type(error).__name__, "error": str(error)})
            self._record_counts(diagnostics, counts)
            self.last_diagnostics = copy.deepcopy(diagnostics)
            raise AdapterStepError(diagnostics) from error

        self._record_counts(diagnostics, counts)
        self.last_diagnostics = copy.deepcopy(diagnostics)
        return diagnostics

    def _record_counts(self, diagnostics, counts):
        diagnostics.update({"per_proxy_calls": counts,
                            "loss_calls": sum(c["loss_calls"] for c in counts.values()),
                            "grad_calls": sum(c["grad_calls"] for c in counts.values()),
                            "cumulative_loss_calls": self.loss_calls,
                            "cumulative_grad_calls": self.grad_calls})

    def state_dict(self) -> dict:
        """Independent CPU tensors and builtins, suitable for torch.save."""
        cpu = lambda tensor: tensor.detach().cpu().clone()
        return {"schema_version": STATE_SCHEMA_VERSION, "method": self.method, "version": self.version,
                "config": asdict(self.config), "names": list(self.names), "seed": self.seed,
                "source": cpu(self.source), "delta": cpu(self.delta),
                "momenta": {name: cpu(value) for name, value in self.momenta.items()},
                "adam_m": cpu(self.adam_m), "adam_v": cpu(self.adam_v),
                "steps": self.steps, "attempts": self.attempts,
                "loss_calls": self.loss_calls, "grad_calls": self.grad_calls,
                "calls_by_proxy": copy.deepcopy(self.calls_by_proxy),
                "augmentation_rng_state": self._augmentation_rng.get_state().clone(),
                "selection_rng_state": self._selection_rng.getstate(),
                "failed": self.failed, "last_diagnostics": copy.deepcopy(self.last_diagnostics)}

    def load_state_dict(self, state: Mapping) -> None:
        """Restore a matching method/config/source; reject accidental pair swaps."""
        if (state["schema_version"] != STATE_SCHEMA_VERSION or state["method"] != self.method
                or state["version"] != self.version or state["config"] != asdict(self.config)
                or tuple(state["names"]) != self.names):
            raise ValueError("Checkpoint schema, method, config, or proxy names do not match")
        saved_source = state["source"].detach().cpu()
        if (saved_source.dtype != self.source.dtype or saved_source.shape != self.source.shape
                or not torch.equal(saved_source, self.source.detach().cpu())):
            raise ValueError("Checkpoint belongs to a different source waveform")

        def restore_tensor(value):
            if (value.shape != self.source.shape or value.dtype != self.source.dtype
                    or not bool(torch.isfinite(value).all())):
                raise ValueError("Checkpoint has an invalid optimizer/waveform tensor")
            return value.detach().to(self.source.device).clone()

        delta = restore_tensor(state["delta"])
        momenta = {name: restore_tensor(state["momenta"][name]) for name in self.names}
        adam_m, adam_v = restore_tensor(state["adam_m"]), restore_tensor(state["adam_v"])
        if bool((adam_v < 0).any()) or bool((delta.abs() > self.config.epsilon).any()):
            raise ValueError("Checkpoint has invalid Adam variance or perturbation")
        if bool(((self.source + delta).abs() > 1).any()):
            raise ValueError("Checkpoint candidate is outside waveform bounds")
        for key in ("steps", "attempts", "loss_calls", "grad_calls"):
            if type(state[key]) is not int or state[key] < 0:
                raise ValueError(f"Checkpoint has invalid count: {key}")
        if state["attempts"] < state["steps"]:
            raise ValueError("Checkpoint attempts cannot be smaller than completed steps")
        calls = copy.deepcopy(state["calls_by_proxy"])
        for key in ("loss_calls", "grad_calls"):
            if any(type(calls[name][key]) is not int or calls[name][key] < 0 for name in self.names):
                raise ValueError("Checkpoint has invalid per-proxy counts")
            if sum(calls[name][key] for name in self.names) != state[key]:
                raise ValueError("Checkpoint total/per-proxy counts disagree")
        augmentation_rng = torch.Generator(device="cpu")
        augmentation_rng.set_state(state["augmentation_rng_state"].detach().cpu())
        selection_rng = random.Random(0)
        selection_rng.setstate(state["selection_rng_state"])
        self.delta, self.momenta = delta, momenta
        self.adam_m, self.adam_v = adam_m, adam_v
        self.steps, self.attempts = state["steps"], state["attempts"]
        self.loss_calls, self.grad_calls = state["loss_calls"], state["grad_calls"]
        self.calls_by_proxy, self.seed = calls, int(state["seed"])
        self._augmentation_rng, self._selection_rng = augmentation_rng, selection_rng
        self.failed = bool(state["failed"])
        self.last_diagnostics = copy.deepcopy(state["last_diagnostics"])


class RGEAdapter(_EnsembleAdapter):
    method = "rge"
    version = "RGE-sharedWhisper-v1"


class DGWEAdapter(_EnsembleAdapter):
    method = "dgwe"
    version = "DGWE-sharedWhisper-v1"
