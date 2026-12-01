"""Decoder-CE and full-frame loss routes for the portable core."""

from __future__ import annotations

from types import SimpleNamespace

from . import backend as base

LOSS_ARMS = {"ce_sum": "decoder_ce", "full_frame": "full_encoder"}

torch, np, sf = base.torch, base.np, base.sf
helpers, a15, MODELS = base.helpers, base.a15, base.MODELS
UTLSAAdapter = base.UTLSAAdapter
audio, tensor_sha, all_cpu = base.audio, base.tensor_sha, base.all_cpu
metrics, synchronize, validate_waveform = (
    base.metrics,
    base.synchronize,
    base.validate_waveform,
)
rng_state, restore_rng, seed_rng = base.rng_state, base.restore_rng, base.seed_rng


class LossAdapter(base.UTLSAAdapter):
    """Use the A15 projected Adam update with a registered ablation loss."""

    def __init__(self, method, source, delta, config):
        if method not in LOSS_ARMS:
            raise ValueError("Unregistered mechanism arm")
        super().__init__(source, delta, config)
        self.method = method

    def step(self, loss_closure):
        objectives = SimpleNamespace(
            loss=lambda name, arm, waveform: loss_closure(name, waveform)
        )
        self.last = a15.update(
            self.source,
            self.delta,
            self.optimizer,
            objectives,
            self.config,
            LOSS_ARMS[self.method],
            self.steps,
            self.steps < 2,
            self.boosts,
        )
        self.boosts = self.last["gradient_boosts"]
        self.steps += 1
        return self.last

    def state_dict(self):
        return {
            **super().state_dict(),
            "method": self.method,
            "loss_arm": LOSS_ARMS[self.method],
            "adapter_class": "loss_backend.LossAdapter",
            "optimizer_class": "torch.optim.adam.Adam",
            "update_function": "frozen_A15.update",
        }

    def load_state_dict(self, state):
        if state["method"] == "utlsa":
            # Only a pristine loss initializer may cross the mechanism label.
            if (
                state["steps"] != 0
                or state["gradient_boosts"] != 0
                or state["last_update"] is not None
                or state["optimizer"]["state"]
            ):
                raise ValueError("An optimized UTLSA checkpoint is not an ablation initializer")
        elif (
            state["method"] != self.method
            or state.get("loss_arm") != LOSS_ARMS[self.method]
            or state.get("adapter_class") != "loss_backend.LossAdapter"
            or state.get("optimizer_class") != "torch.optim.adam.Adam"
            or state.get("update_function") != "frozen_A15.update"
        ):
            raise ValueError("Mechanism checkpoint identity mismatch")
        super().load_state_dict({**state, "method": "utlsa"})


class Objectives(base.Objectives):
    """Objective setup that retains the exact full-frame/decoder routes."""

    def setup(self, method, target, pair_id):
        self.loss_arm = LOSS_ARMS[method]
        if method == "full_frame":
            for name, proxy in self.proxies.items():
                self.clock.check(self.minimum_reserve)
                self.record("target_encoder_forward_started", name)
                proxy.set_target(target, mask=False)
                self.record(
                    "target_encoder_forward_completed",
                    name,
                    valid_frames=proxy.valid_frames,
                    target_tensor_sha256=tensor_sha(proxy.target),
                )
        else:
            # Frozen token records include decoder prefix, labels, and EOS.
            super().setup(method, target, pair_id)

    def loss(self, name, arm, waveform):
        if arm != "decoder_ce":
            raise ValueError("Unexpected A18 closure route")
        return super().loss(name, self.loss_arm, waveform)


def make_adapter(method, source, initial, config):
    adapter = LossAdapter(method, source, initial["delta"], config)
    adapter.load_state_dict(initial)
    return adapter


__all__ = [
    "LOSS_ARMS", "LossAdapter", "MODELS", "Objectives", "UTLSAAdapter", "a15", "all_cpu", "audio",
    "helpers", "metrics", "np", "restore_rng", "rng_state", "seed_rng", "sf",
    "synchronize", "tensor_sha", "torch", "validate_waveform", "make_adapter",
]
