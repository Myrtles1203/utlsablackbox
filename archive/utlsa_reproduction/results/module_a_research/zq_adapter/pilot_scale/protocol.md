> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/pilot_scale/protocol.md`；源文件SHA-256：`d976db6be656dc0acff06bc0ec823955e2d21e732d03f4d642ba60d5a88339f5`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# One-pair gradient-scale calibration v1: prepared, not executed

The root specified this bounded proxy-only pilot after independent CPU preflight passed. GPU reservation ceiling is 0.15 GPU hours (540 process seconds, including initialization, verification, loading, failures, calibration and the outer-step check). A device has not been granted. No command in this protocol authorizes executing it before the root releases its device reservation.

Use exactly the `greeting` development pair in the parent manifest and seed 0. This pair cannot be an independent confirmation sample. Keep the parent's four local frozen FP32 proxies, target text/audio, RMS loss normalizations, source denominator floor, MFCC settings, projection and final-only rule. Nothing uses current A10 victim outcomes. No proxy or victim decode is permitted.

CPU preparation verifies the parent inventory and source/target bytes, makes a separate right-zero-padded/truncated target tensor of source length, and registers `init_scale = 0.5 * 0.025 / max(abs(aligned_target))`. Fail if that denominator is nonfinite or at most `1e-12`; there is no fallback. Store the exact projected starting delta before any GPU work. The original target remains intact. `epsilon=.025`, `eta=.5`, `sigma=.001`; the later candidate outer-iteration ceiling is 10000 so the 300-second candidate wall budget is intended to bind.

Measure each proxy's ASR input gradient at that same **noiseless** fixed initial delta, along with the relative-amplitude and MFCC component gradients at exactly that point. All waveforms retain the local valid-audio clipping. Save all six raw waveform-shaped gradients, their tensor/file SHA, losses and RMS. The four ASR gradients each require one frozen-model forward/backward; the two regularizer gradients require no model call. The median of four RMS values is the arithmetic average of the middle two.

Apply these registered rules exactly once:

```
m = median(per_proxy_ASR_gradient_RMS)
c1 = clip(.1*m / relative_gradient_RMS, 1e-8, 1)
c2 = clip(.1*m / MFCC_gradient_RMS,     1e-8, 10)
mean_combined_gradient = mean(g_ASR_i + c1*g_relative + c2*g_MFCC)
alpha = clip(.1*.025 / RMS(mean_combined_gradient), 1e-5, 1)
```

Fail on any nonfinite gradient/scalar or any denominator at most `1e-12`, without an automatic alternative. Compute the combined gradient by linearity of the already measured gradients at the shared point, requiring no further model call. Save its entire tensor; preserve raw unclipped coefficients, explicit clipping flags/bounds and all RMS values. Record cancellation as `RMS(mean_ASR)/median_ASR_RMS` (null if zero median), and `RMS(mean_combined)/mean(per_proxy_combined_RMS)`. Cancellation does not license a different rule; the fixed alpha bounds apply. A failed or clipped calibration is retained as evidence and is never silently replaced with tuned values.

Write `calibrated_config.json` **before** the test update, with a pending-check status that the parent's generator rejects. Then, using the exact selected coefficients and the frozen sigma, perform one complete ten-gradient sequential-memory outer iteration. This step uses shuffled proxies and independent Gaussian draws per proxy, shared across that proxy's historical points. Save every event and delta/RNG/history checkpoint. Check finite values, Linf/audio bounds, exactly one completed outer iteration, cleared partial memory and bitwise equality of delta when loading the checkpoint into a CPU state object. This CPU state check validates serialization/state identity, not GPU-versus-CPU pretrained-model numerical agreement. Do not change alpha or any other coefficient after inspecting the outer step. Only a passing check writes `validated_config.json` with identical coefficients, a hash of the unchanged calibrated file and the parent's accepted preregistration status. A failed check leaves only the pending configuration; retain all artifacts and costs.

The pilot is not a 300-second efficacy attempt, does not select among audio outputs and does not contribute to a method success-rate denominator. It does contribute to the complete development/cost ledger, including failed attempts. No WAV or ASR output is produced. The full 300-second comparison is a later root decision. Root review of this code/protocol and explicit device assignment precede any pilot run. The test run cannot itself authorize a comparison or confirmation run.

Preparation commands, all CPU-only:

```bash
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python test_calibration.py
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python pilot.py prepare
```

Execution command **only after the root grants the named device/reservation**:

```bash
PYTHONDONTWRITEBYTECODE=1 python pilot.py run --device cuda:N --reservation-id ROOT_GRANTED_ID --attempt pilot-001
```

`pilot_seal.json` hashes the pilot code, tests, protocol, CPU validation/log, exact initial tensor file and parent inventory. Parent inventory hashes exact model weights, tokenizers, inputs, adapter code and external frontend. Every pilot attempt is a new directory; failure JSON and stage logs preserve interrupted/negative cases. Runtime code checks all seals before loading a model. The watchdog reserves five seconds of the 540-second cap for final records; it is best effort for noninterruptible GPU operations, and measured overruns fail and remain charged.
