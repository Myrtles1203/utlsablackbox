"""The registered projected Adam update used by the loss/encoder arms.

This function is intentionally small and statement-for-statement equivalent
to the frozen A15 update: losses accumulate through one ``delta.grad`` buffer,
the optional low-gradient boost is applied before Adam, and both the epsilon
and waveform-bound projections are performed after ``optimizer.step``.
"""

from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path

import torch


def update(source, delta, optimizer, objectives, config, arm, step, smoke, boosts):
    """Run one accumulated multi-proxy update and return JSON-safe diagnostics."""

    optimizer.zero_grad(set_to_none=True)
    per_model, proxy_gradients = {}, {}
    for name in config["surrogates"]:
        prior = delta.grad.detach().clone() if smoke and delta.grad is not None else None
        loss = objectives.loss(name, arm, source + delta)
        if not torch.isfinite(loss):
            raise ValueError("Nonfinite objective")
        per_model[name] = loss.detach().item()
        loss.backward()
        if smoke:
            gradient = delta.grad if prior is None else delta.grad - prior
            magnitude = gradient.abs().mean().item()
            assert torch.isfinite(gradient).all() and magnitude > 0
            proxy_gradients[name] = magnitude
    gradient = delta.grad
    if gradient is None or not torch.isfinite(gradient).all():
        raise ValueError("Missing or nonfinite audio gradient")
    gradient_mean = gradient.abs().mean().item()
    if smoke:
        assert gradient_mean > 0
    boost = step % 20 == 0 and gradient_mean < 1e-7
    if boost:
        gradient.mul_(1e5)
        boosts += 1
    optimizer.step()
    with torch.no_grad():
        delta.clamp_(-config["epsilon"], config["epsilon"])
        delta.copy_((source + delta).clamp(-1, 1) - source)
    return {
        "losses_per_proxy": per_model,
        "loss_before_update": sum(per_model.values()),
        "gradient_abs_mean_before_boost": gradient_mean,
        "gradient_boost_applied": boost,
        "gradient_abs_mean_per_proxy_smoke": proxy_gradients,
        "gradient_boosts": boosts,
    }


def update_source_audit() -> dict:
    """Compare the shipped body with the independently recorded A15 AST hash.

    Function docstrings and source locations do not enter the hash. The
    reference digest in PROVENANCE.json was computed from the original source,
    so this check does not need the historical project on an exported worker.
    """

    node = next(
        node for node in ast.parse(Path(__file__).read_text()).body
        if isinstance(node, ast.FunctionDef) and node.name == "update"
    )
    statements = node.body
    if (statements and isinstance(statements[0], ast.Expr)
            and isinstance(statements[0].value, ast.Constant)
            and isinstance(statements[0].value.value, str)):
        statements = statements[1:]
    body = ast.Module(body=statements, type_ignores=[])
    dump = ast.dump(body)
    actual = hashlib.sha256(dump.encode()).hexdigest()
    provenance = json.loads(Path(__file__).with_name("PROVENANCE.json").read_text())
    reference = provenance["body_ast"]["update"]["reference_sha256"]
    return {"ast_identical": actual == reference, "update_ast_sha256": actual,
            "reference_ast_sha256": reference}


__all__ = ["torch", "update", "update_source_audit"]
