> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/trajectory_check/README.md`；源文件SHA-256：`17b28965a36fbd34f3791c0100a7ae6cac82abcf79c9e253b548c38db7904cd3`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Original / rewritten GPU short trajectory check

This directory contains one registered, local surrogate-only comparison on the
historical source2 / target3 development pair. Reference sentences are offline
ASR strings; the experiment calls no victim, decoder, agent or external tool.

The frozen plan is in [protocol.md](protocol.md). The unmodified original
`Audio_UTLSA_Attack` and `HuanranAudioAttackModel` are actually imported and
called. The rewritten `EncoderSurrogate` and `attack` are also actually called.
No source file outside this directory was edited. Code, protocol, model files,
decoded waveforms and the saved initial delta were sealed before GPU execution.
`input_seal.json` SHA256 is
`2d46d0763d3be7b66419fff5c648d6ee2b6e53b9e5f605980e79f996f83ae330`.

## Findings

All four actual attacks completed, with exactly one injected delta and 64 Adam
steps each; all patches were restored. Both encoder state and frontend outputs,
independently computed target features, and all seven fixed-input per-surrogate
losses match bitwise. GPU input gradients vary even for repeats of the same
implementation on the same waveform and frozen target features.

For fixed-input summed gradients, cross-method relative L2 differences are
`2.58e-7`–`8.91e-7`; the corresponding maximum within-method repeat differences
are `2.76e-7`–`8.87e-7`. Across the seven checkpoints, the largest cross-method
max-absolute difference is 0.889–1.231 times the matching repeat maximum. Some
individual comparisons exceed that observed maximum, but no checkpoint has all
four cross-method pairings above it. Two repeats do not establish a distribution
or a statistical significance threshold.

By step 64, projected-waveform max-absolute differences are **0.038415 old-old**,
**0.043930 new-new**, and **0.035137–0.043345 across methods**. The largest
cross-method difference is 0.987 times the larger repeat difference. This
supports treating accumulated GPU variation as a material part of this
trajectory comparison. It provides no evidence of a systematic rewritten-code
defect and does not prove exact GPU trajectory equivalence.

The actual pre-Adam gradient equals the per-model sum in **medium → small →
base order for the original** and **base → small → medium order for the
rewrite**, at every recorded checkpoint. A first CPU analysis labelled these
sums using hook-dictionary insertion order, which itself differs between the
methods. `review_analysis.py` corrects only this audit's labels with explicit
model names, preserves the first output as `analysis_before_cpu_review.json`,
and leaves all trajectory/cross/repeat metrics unchanged. It was added after
the GPU run; the originally frozen code and seal remain unchanged.

The preregistered strict deterministic diagnostic failed at its first backward:
PyTorch 2.6.0 reports no deterministic CUDA implementation for
`reflection_pad1d_backward_out_cuda`. The complete traceback is preserved. No
backend or precision workaround was applied. This identifies an unsupported
operation; it does not establish that it is the only source of GPU variation.

The conservative GPU charge is **127.047709 seconds = 0.0352910303 GPU-hours**,
including loading, model/frontend audit, hook overhead, all primary/fixed-input
work and the failed strict diagnostic. CUDA event span is 126.768969 seconds.
CPU preparation, verification, analysis and review wall times are separately
listed in `summary.json`; `run.time` also preserves total process CPU user/system
times and wall time. No victim was called, and no 2500-step experiment was run.

The next diagnostic that best isolates numerical equivalence is a separately
registered, forward-identical deterministic reflect-padding backward, followed
by a small same-input/Adam comparison. That has not been implemented here. For
the broader module-A question, combine this result with the separate proxy vs
held-out transcription diagnosis; if the proxies hit but the held-out model
fails, a small paired initialization/transfer study is more informative than
using a single long-trajectory mismatch as evidence of an implementation bug.

## Configuration and instrumentation

The fixed order is **old1 / new1 / new2 / old2**, each 64 steps, epsilon 0.025,
Adam learning rate 0.0015, one restart, frozen base/small/medium in this order,
FP32/SDPA, TF32 disabled, `cuda:1`. Each attack receives the exact
`inputs.pt:initial_delta` tensor, whose tensor SHA256 is
`a1de3d177b4cadf9690986029f603127f206af01a7753ee4ac031c4d0b28a9ef`.
The draw is newly registered from a CPU generator; it is not represented as the
historical CUDA RNG initialization. Original MP3s and all surrogate model files
match the historical retry input seal. Decoded waveforms match its FLOAT WAVs
bitwise.

`instrument.py` temporarily patches only the uniquely matched `uniform_` call
and `Adam.step` inside a context manager. It checks the caller's actual code
object, tensor shape/dtype/device/leaf status and uniform bounds. It asserts one
initialization and exactly 64 updates per run and restores both original methods
in `finally`. Forward/full-backward module hooks observe losses and input
gradients without returning replacements. `instrument_checks.json` retains CPU
checks of ordinary, exceptional and postcondition-failure restoration, rejection
of duplicate/wrong initialization calls, an analytic hook gradient, and a
two-step observer/Adam/projection check.

Old/new model instances are independently loaded from identical files; no
weights or frontend are rebound for the primary trajectories. The
`equivalence_{base,small,medium}.json` files retain every encoder state-tensor
hash, Mel-buffer hash, actual attention classes, frozen FP32 checks, storage
identity checks and three raw frontend comparisons. The original loss sums
three model outputs before one backward; the rewrite performs three successive
backwards. This is an instrumented GPU comparison, including instrumentation
synchronization and overhead.

## Files and tensor schema

- `summary.json`: compact machine-readable results and costs.
- `analysis.json`, `comparison_table.md`: all four cross-method pairings and both
  within-method repeats at each checkpoint. Each reported repeat floor is the
  larger old-old/new-new difference for that exact metric, step and surrogate.
- `{old1,new1,new2,old2}/steps.jsonl`: all 64 per-surrogate pre-update losses and
  actual pre-Adam gradient magnitudes. New runs also preserve their original
  attack function's `actual_attack_progress.jsonl`.
- `{old1,new1,new2,old2}/step_{001,002,004,008,016,032,064}.pt`: pre-update waveform
  and delta, per-surrogate input gradients, actual gradient passed to Adam, Adam
  state before/after, unprojected post-Adam delta, projected delta and waveform.
  Adam state retains `step`, `exp_avg`, `exp_avg_sq` and all parameter groups.
- Each trajectory's `target_features.pt`, `final_waveform.pt`, `run.json`:
  independently recomputed target features/mask length, final tensor and counts.
- `same_input_ordinary/step_*_{old1,new1,new2,old2}.pt`: at each old1 pre-update
  checkpoint waveform, evaluate old/new/repeats in the fixed four-run order.
  Both wrappers explicitly use the same saved old1 target tensors here. Files
  contain the exact waveform, each surrogate loss/gradient and the actual
  summed input gradient. There is no optimizer in this diagnostic.
- `same_input_deterministic/` exists only if ordinary fixed-input repetition
  varies. Its preregistered two checkpoints enable strict deterministic
  algorithms and retain SDPA/the existing backend enable flags. Unsupported
  errors, if any, are retained in `deterministic_exception.json`.
- `prepare.log`, `run.log`, `run.time`, `execution.json`: execution provenance,
  raw original-class stdout, resource data and conservative GPU wall accounting.
  The event timing is a GPU-associated span, not a compute-only profiler total.
- `artifact_sha256.json`: hashes of raw artifacts and machine-readable results.

Two repeats give observed repeat differences, not a noise distribution or a
significance test. A larger cross-method trajectory distance can arise after
the waveform inputs diverge; the fixed-input diagnostic directly measures
that distinction. This one development pair and initialization cannot establish
long-trajectory equivalence, ASR success, or transfer performance.

## Commands

The original execution used the frozen environment and commands below, from
this directory, with bytecode writes disabled. The preparation/run commands
refuse to overwrite an existing registered attempt.

```bash
export PYTHONDONTWRITEBYTECODE=1
$WORKSPACE/TriShardBench/.venv/bin/python trajectory.py prepare > prepare.log 2>&1
/usr/bin/time -v -o run.time $WORKSPACE/TriShardBench/.venv/bin/python trajectory.py run > run.log 2>&1
$WORKSPACE/TriShardBench/.venv/bin/python analyze.py > analysis.log 2>&1
$WORKSPACE/TriShardBench/.venv/bin/python review_analysis.py > review_analysis.log 2>&1
/usr/bin/time -f '{"wall_seconds": %e, "user_seconds": %U, "system_seconds": %S}' -o final_seal_verification.time $WORKSPACE/TriShardBench/.venv/bin/python trajectory.py verify > seal_verification.log 2>&1
$WORKSPACE/TriShardBench/.venv/bin/python finalize.py
```

The frozen `run.sh` contains only the first three Python invocations: prepare,
GPU run, and `analyze.py`. It stops at the initial CPU analysis. It does **not**
run `review_analysis.py`, the timed seal verification, or `finalize.py`, and
therefore does not reproduce the final reviewed outputs by itself. Running
`analyze.py` recreates the initial accumulation-order labels; always follow it
with `review_analysis.py` to apply the documented correction. Run the timed
verification successfully before `finalize.py`, which records that verification's
CPU cost and refreshes the final artifact manifest.

For the existing raw artifacts, this complete CPU-only sequence regenerates
the reviewed analysis and final manifest without another GPU attempt:

```bash
export PYTHONDONTWRITEBYTECODE=1
$WORKSPACE/TriShardBench/.venv/bin/python analyze.py > analysis.log 2>&1
$WORKSPACE/TriShardBench/.venv/bin/python review_analysis.py > review_analysis.log 2>&1
/usr/bin/time -f '{"wall_seconds": %e, "user_seconds": %U, "system_seconds": %S}' -o final_seal_verification.time $WORKSPACE/TriShardBench/.venv/bin/python trajectory.py verify > seal_verification.log 2>&1
$WORKSPACE/TriShardBench/.venv/bin/python finalize.py
```

For an independently registered GPU rerun, copy `protocol.md`, `instrument.py`,
`trajectory.py`, `analyze.py`, `run.sh`, `review_analysis.py`, and `finalize.py`
into a new sibling directory at the same depth and execute the full first
command block there. `trajectory.py` resolves its output directory from its own
path. The frozen `run.sh` contains the original absolute directory, so use the
direct commands in the new directory; preserve the original frozen files.
