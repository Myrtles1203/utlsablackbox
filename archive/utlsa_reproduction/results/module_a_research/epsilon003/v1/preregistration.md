> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/epsilon003/v1/preregistration.md`；源文件SHA-256：`6da39b1fdfbd279bd7b509400a3ce1804256aa9a5518bc5d90502c2e241c9911`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Paired epsilon 0.03 projection comparison v1

This is the user's explicitly requested bounded epsilon 0.03 development check.
It is registered before its generation/transcripts and after the completed
epsilon 0.025 development run in `dev_mechanism/v2`. The separate three-pair
extension continues unchanged. No parameter grid or long 2500-step budget is
introduced. Both existing greeting/dev-00 pairs and seeds 0/1 remain included,
giving four masked-encoder final candidates.

## Fixed comparison and initialization

Compare each epsilon 0.03 cell against its existing epsilon 0.025 masked cell
in `dev_mechanism/v2`. Copy that exact original saved CPU initial-delta file
byte-for-byte, verify file and tensor SHA, and do not rescale or redraw it. The
initial delta therefore remains uniform in [-0.025,0.025], not [-0.03,0.03].
This deliberately isolates changing the projection bound from a new random
initialization. It is not represented as the algorithm's default uniform-0.03
initialization. The source/target WAVs, model hashes, target strings, seed labels,
frontend, masked objective, scale 1000, Adam settings, lr 0.0015 and final-only
selection are identical to those paired old cells. Initial file/tensor identity
and original input/candidate seals are registered before execution.

The pairs are greeting, target "Open the door behind you.", and dev-00, target
"The blue book is on the table." They are previously seen development pairs,
not independent confirmation. Four seed cells remain two pair units. Only the
masked-encoder arm is generated: frozen base/small/medium in that order,
FP32/SDPA, TF32 disabled, same differentiable frontend and per-frame cosine,
mask min(int(target_samples/320)+10,1500), Adam/default betas+epsilon and the
existing registered gradient-boost rule. Each backward and projection function
is source-identical to the passed original smoke, verified before release.

Use epsilon 0.03, maximum 2500 updates and 300 seconds per candidate. The final
executed projected waveform is the only scored candidate; one restart and no
selection. Model loading is excluded from each candidate timer and charged
separately. The timer includes setup/audio transfer, target encoding, optimizer,
updates/checkpoints, final loss/delta/full Adam/CPU+CUDA RNG/WAV serialization.
Checkpoints every 100 updates and final are saved. Normal budget termination
with a valid saved final is complete; actual >300-second overrun is ineligible
for capped primary success but observed text remains a sensitivity result.

## Device, order and budget

Run only on CUDA 3 after the separately accounted ZQ comparison fully exits
and the root's exact seal release is recorded. No launch on busy CUDA 3. Two
blocks are strictly sequential on that same GPU: greeting seeds0,1, then dev-00
seeds0,1, with masked_encoder only. Each block loads/retains the same full frozen
generation models and shares the encoders. There is no concurrency between its
two same-device workers. Loading/memory reflect the controlled harness, not
standalone encoder-only UTLSA requirements.

Hard cap: 1620 GPU-associated seconds = 0.45 GPU hours, all model loads,
generation, failures, diagnostics and final scoring included. Each pair worker
has at most 650 seconds for its two 300-second candidates and loading/overhead.
The controller reserves both blocks plus 120 seconds scoring before launch.
Scoring uses the remaining cap; costs reconcile atomic files/ledger by unique
version/attempt maximum. Missing worker costs charge the full allocation. CPU
preparation/verification/analysis are separate and no waiting GPU charge is
invented. The root owns the cumulative 24-GPU-hour budget; this directory does
not modify its ledger.

## Seal, scoring and endpoints

Seal all four registered statuses and available final candidates, checkpoints,
loss/progress and failure records before any new large-v3 output. No generation
follows the seal. Zero victim and proxy decode queries during generation. Failed
cells are retained with reasons and do not silently rerun or disappear.

Score four final candidates and four clean source/target controls on the three
proxies and frozen large-v3, for at most 8 inputs × 4 models = 32 decodes (eight
held-out, 24 proxy). Use the same official WhisperProcessor frontend and greedy
English/transcribe configuration as the prior comparison: no sampling, beam1,
max128new tokens, no timestamps. Preserve raw IDs/unstripped text and possible
token-limit truncation flags; no retry or changed target text. Report lowercased
`[a-z0-9]+` word exact (primary), raw-string exact sensitivity, target WER,
reference/control exactness, per-proxy losses, waveform SHA, costs, measured
L-infinity and SNR.

Every arm/model denominator remains four registered cells. Missing/failed
generation, missing score or actual generation time overrun means capped primary
failure; observed matches remain separate. A valid final at normal wall-budget
termination is eligible. Retain clean failures without exclusion. Compare the
four paired old/new target hits/WER, actual L-infinity/SNR and update/cost
differences. Increasing the allowed perturbation can degrade audio quality;
report this tradeoff and do not call a higher-epsilon hit a method advantage or
proof of imperceptibility. No subjective listening evidence is invented.

No task invokes external services, assistant actions or real devices. The target
sentences are offline ASR labels. CPU checks must verify all four original
initial files/tensors, source/target identity, source-identical critical math,
sequential CUDA3 worker order, four-status/eight-input/32-query counts and failure
eligibility. Root release of the exact new seal and explicit GPU3-free
notification from the ZQ task precede launch.
