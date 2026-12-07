> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/trajectory_check/protocol.md`；源文件SHA-256：`386b75b6265a97bfa0ede52d55364ba2b0b56251ff77481fbc0deb51651d57f3`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Frozen short trajectory protocol

This is a local ASR surrogate experiment. The source and target sentences are
reference transcription strings only. No victim, decoder, agent, or external tool
is called by the experiment.

## Primary comparison

- Archived classes: `Audio_UTLSA_Attack` in the original `attacks_audio.py` and
  `HuanranAudioAttackModel` in the original `surrogates_audio.py`. These files are
  imported by absolute path and never edited. The original attacker is actually
  called, including its summed-loss backward, boosting check, projected Adam, and
  final surrogate evaluation.
- Rewritten classes/function: actual `EncoderSurrogate` and `attack` imported
  from `utlsa_reproduction/attack.py`; no replacement optimization loop.
- source2.mp3 / target3.mp3, verified against the historical retry input seal.
  Decode, resample to 16 kHz, then mean channels on CPU using the historical
  torchaudio procedure. Save the decoded float32 tensors and compare them with
  the historical float WAVs.
- base/small/medium in that order; the current local model files must match all
  their hashes in `greeting_eps0025_s2500_r1_retry/input_seal.json`.
- epsilon 0.025, Adam learning rate 0.0015, 64 steps, one restart, target masking,
  float32, SDPA, TF32 disabled, `cuda:1`, four CPU threads.
- Save one CPU-generator-seed-0 float32 uniform initial delta in `inputs.pt`
  before any GPU run. Its tensor SHA and file SHA are sealed. All four attacks
  receive that exact saved tensor, not just a common RNG seed. This CPU-generated
  initial tensor is not claimed to reproduce the historical CUDA RNG draw.
- The exact run order is old1 / new1 / new2 / old2 in one isolated process.
  Independent old/new instances are loaded from identical frozen files. Compare
  every encoder state tensor, frontend buffer, model config, dtype and attention
  implementation; report whether they match. Weights are not secretly rebound.
- Each run recomputes and saves its own target features. Save loss by surrogate
  at every step; raw input gradients per surrogate, the actual pre-Adam gradient,
  pre/post Adam state and delta, and projected waveform at steps
  1, 2, 4, 8, 16, 32, 64. Save all final tensors and complete per-step logs.
- Report old-old and new-new repetition differences alongside every old-new
  comparison. A positive difference alone is not evidence of an implementation
  mismatch. Compare against the maximum within-method repetition difference
  for the corresponding metric, checkpoint and surrogate; a zero repeat floor
  is stated explicitly.

## Instrumentation, checks, and restoration

The only patched tensor/optimizer operations are `Tensor.uniform_` and
`Adam.step`, temporarily and process-locally inside a context manager. The
uniform patch rejects every call except exactly one from the actual attack
function's code object with the sealed shape, float32 dtype, GPU, bounds and
uninitialized/zero leaf tensor expected by that function. It copies the saved
delta and verifies bitwise identity. Adam observations reject any optimizer
parameter other than that exact tensor and require exactly 64 steps. The
original methods are restored with `finally`, on normal completion, exception,
and postcondition failures. CPU smoke checks exercise all three paths and
reject extra/wrong initial tensors before the GPU run.

Read-only forward/full-backward module hooks observe per-model losses and input
gradients. They return no replacement tensors. Full backward hooks add PyTorch
views to module boundaries. Both methods receive the same instrumentation. This
experiment therefore compares instrumented implementations; their overhead and
synchronization are included in measured GPU-associated wall time. CPU smoke
checks verify their values against a known analytic gradient. Projected deltas
are observed at the following first-surrogate forward, after the caller's
projection, with the last projection observed on return/final evaluation.

## Same-input diagnostic

At each of the seven old1 pre-update checkpoint waveforms, evaluate the frozen
old1 target feature tensors on both wrappers, in old1 / new1 / new2 / old2 order.
The original attacker's `_compute_loss` is called for summed-loss backward.
For the new method, its per-surrogate forward/backward schedule is evaluated
without an optimizer; this diagnostic is explicitly not another trajectory.
Save each individual input gradient and the actual summed input gradient.
Fixing both the waveform and target features separates accumulated trajectory
drift from objective/backward differences and ordinary GPU repeat variation.

If ordinary same-input repeats vary, an optional strict deterministic diagnostic
may repeat only steps 1 and 64 with `torch.use_deterministic_algorithms(True)`.
SDPA and the existing enabled backend set are retained. Unsupported kernels or
errors are preserved and reported. No silent backend replacement, precision
change, or deterministic trajectory rerun is allowed. This conditional protocol
is frozen before observing results, and activation is announced before running.

## Budget and scope

At most 1080 seconds = 0.30 GPU-hours, counted conservatively as all wall time
from first GPU initialization through synchronization after final GPU work,
including loading and instrumentation. A 1020-second internal deadline reserves
60 seconds for cleanup; if reached, preserve the incomplete attempt. CPU-only
preparation and analysis wall times are reported separately, together with the
experiment process's user/system CPU times. No 2500-step run and no victim calls.
All new code and artifacts remain inside this directory. Freeze the protocol,
instrumentation code, input tensor identities and model file hashes before GPU
execution; recheck the seal at execution start.
