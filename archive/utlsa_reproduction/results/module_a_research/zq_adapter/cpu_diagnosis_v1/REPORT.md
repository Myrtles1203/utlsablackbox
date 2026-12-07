> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/cpu_diagnosis_v1/REPORT.md`；源文件SHA-256：`760175110f2e3346ee4eeff95729f598bc40fc90b59a2e4d70c8b1d468ab1438`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# CPU diagnosis of the frozen local ZQ comparison

All four local candidates failed to reach the target on every optimization proxy and on large-v3. This weak local baseline does not establish a UTLSA advantage over the published ZQ-Attack. The current result is retained without tuning.

This report replays 32 saved first/last historical points on CPU. Each shared-noise SHA matches its recorded event; all first points match the exact saved initial delta. No ASR model was loaded, no candidate was changed, no decode was performed and CUDA remained uninitialized. Paired regularizer gradients use the same historical delta with and without its registered Gaussian noise.

| Pair | Seed | Proxy | First text loss | Last text loss | First total gradient RMS | Last total gradient RMS |
|---|---:|---|---:|---:|---:|---:|
| greeting | 0 | wav2vec2-base-960h | 9.0648 | 3.6181 | 1.9670 | 0.4618 |
| greeting | 0 | data2vec-audio-base-960h | 7.6066 | 3.5297 | 1.7194 | 0.2972 |
| greeting | 0 | hubert-large-ls960-ft | 8.4698 | 3.9997 | 1.4951 | 0.4266 |
| greeting | 0 | whisper-small | 4.6400 | 4.2247 | 0.7623 | 0.3810 |
| greeting | 1 | wav2vec2-base-960h | 9.4496 | 3.8187 | 2.0514 | 0.5928 |
| greeting | 1 | data2vec-audio-base-960h | 7.7682 | 3.4769 | 1.8819 | 0.5548 |
| greeting | 1 | hubert-large-ls960-ft | 8.4315 | 3.8596 | 17.2016 | 0.3858 |
| greeting | 1 | whisper-small | 4.6512 | 4.1037 | 0.7864 | 0.2801 |
| dev-00 | 0 | wav2vec2-base-960h | 4.3808 | 2.5372 | 1.8837 | 0.9263 |
| dev-00 | 0 | data2vec-audio-base-960h | 5.3776 | 3.1098 | 1.9125 | 0.5908 |
| dev-00 | 0 | hubert-large-ls960-ft | 5.7781 | 3.0256 | 1.4534 | 0.5970 |
| dev-00 | 0 | whisper-small | 4.6092 | 3.6765 | 0.7580 | 0.2927 |
| dev-00 | 1 | wav2vec2-base-960h | 4.4119 | 2.6406 | 4.3537 | 0.5149 |
| dev-00 | 1 | data2vec-audio-base-960h | 5.3910 | 3.2824 | 1.8881 | 0.6951 |
| dev-00 | 1 | hubert-large-ls960-ft | 5.9185 | 3.0771 | 1.5788 | 0.7162 |
| dev-00 | 1 | whisper-small | 4.6075 | 3.6632 | 0.8067 | 0.2729 |

First/last means the first/last logged gradient evaluation for that proxy, possibly at different historical points. The scalar units differ across models/objectives. All text losses fell, but none of the final proxy decodes reached the target; scalar loss decline cannot replace the target transcript endpoint.

| Pair | Seed | Proxy | Initial relative grad RMS: clean → noisy | Initial MFCC grad RMS: clean → noisy | Estimated noisy ASR grad RMS |
|---|---:|---|---:|---:|---:|
| greeting | 0 | wav2vec2-base-960h | 0.2212 → 0.2404 | 0.0194 → 0.0719 | unavailable |
| greeting | 0 | data2vec-audio-base-960h | 0.2212 → 0.2403 | 0.0194 → 0.0712 | 1.5843 |
| greeting | 0 | hubert-large-ls960-ft | 0.2212 → 0.2405 | 0.0194 → 0.0718 | 1.3137 |
| greeting | 0 | whisper-small | 0.2212 → 0.2407 | 0.0194 → 0.0712 | 0.3598 |
| greeting | 1 | wav2vec2-base-960h | 0.2212 → 0.2400 | 0.0194 → 0.0725 | 1.9214 |
| greeting | 1 | data2vec-audio-base-960h | 0.2212 → 0.2408 | 0.0194 → 0.0712 | unavailable |
| greeting | 1 | hubert-large-ls960-ft | 0.2212 → 0.2406 | 0.0194 → 0.0712 | 17.2055 |
| greeting | 1 | whisper-small | 0.2212 → 0.2400 | 0.0194 → 0.0717 | 0.3968 |
| dev-00 | 0 | wav2vec2-base-960h | 0.3050 → 0.3052 | 0.0235 → 0.0731 | unavailable |
| dev-00 | 0 | data2vec-audio-base-960h | 0.3050 → 0.3053 | 0.0235 → 0.0736 | 1.8123 |
| dev-00 | 0 | hubert-large-ls960-ft | 0.3050 → 0.3053 | 0.0235 → 0.0742 | 1.2666 |
| dev-00 | 0 | whisper-small | 0.3050 → 0.3052 | 0.0235 → 0.0739 | 0.2042 |
| dev-00 | 1 | wav2vec2-base-960h | 0.3050 → 0.3052 | 0.0235 → 0.0728 | 4.3159 |
| dev-00 | 1 | data2vec-audio-base-960h | 0.3050 → 0.3052 | 0.0235 → 0.0739 | unavailable |
| dev-00 | 1 | hubert-large-ls960-ft | 0.3050 → 0.3053 | 0.0235 → 0.0726 | 1.3705 |
| dev-00 | 1 | whisper-small | 0.3050 → 0.3053 | 0.0235 → 0.0745 | 0.3305 |

Gaussian sigma=.001 increases initial MFCC gradient RMS by about 3.09–3.74× across these paired points; relative gradient RMS changes by about 1.0005–1.0884×. The weighted MFCC gradient has c2=10. Late-point paired MFCC ratios are much smaller (about 1.020–1.065×), showing that the initial noiseless scale snapshot is not a stable description of the whole trajectory. These are paired regularizer measurements, not ASR robustness estimates.

The greeting noiseless pilot ASR RMS values were 47.6771 (wav2vec2), 5.6368 (data2vec), 61.0532 (HuBERT) and 0.1718 (Whisper-small). Where accumulator state retains the actual noisy total gradient, subtracting the CPU-computed weighted regularizer gradients estimates noisy ASR RMS at the same initial delta: data2vec 1.5843 for seed0 (0.281× pilot), HuBERT 1.3137 for seed0 (0.0215×) and 17.2055 for seed1 (0.282×), wav2vec2 1.9214 for seed1 (0.0403×). Whisper-small instead increases to 0.3598/0.3968 (2.09/2.31×). Gaussian effects are model- and draw-dependent; a blanket reduction claim would be wrong.

The full pilot outer step moved only 5.17145e-5 waveform RMS from its initialization even though alpha was calibrated from a noiseless mean combined gradient toward an unconstrained .0025 RMS step before eta/history/projection effects. That mismatch, the paired MFCC increase, and CTC gradient changes make sigma a plausible one-factor diagnostic. This evidence does not determine sigma's causal effect on success; the sequential history, eta, cancellation and projection also affect the final update. c1/c2 were clipped at their registered upper bounds, so the requested unconstrained relative scale was not attained. No value is changed here.

Estimated ASR gradients are available only when checkpoint accumulation retains the relevant total gradient. They involve float32 accumulator rounding and CPU/GPU regularizer differences; completed proxies clear their accumulator, so those gradients are marked unavailable rather than inverted through projection. Maximum recomputed regularizer loss difference from the GPU log is 1.82e-5 for relative and 1.91e-6 for MFCC; maximum reconstructed total RMS difference from the log is 2.62e-6. Full paired gradients and exact checkpoint paths/hashes are retained in diagnosis.json and paired_regularizer_gradients.pt.

A defensible next diagnostic is a newly registered one-factor sigma=0 version with every other coefficient, input, initial delta, source/target permission, absolute epsilon, final-only rule, 300-second ceiling and decoder fixed. Proposed cells: greeting seed0 and dev-00 seed0. Keep both existing sigma=.001 negatives as comparators and count all new costs/failures. This is a proposal only: no new GPU work is authorized or performed by this CPU analysis.

CPU diagnostic autograd/replay wall time: 0.871 seconds; GPU seconds: 0.
