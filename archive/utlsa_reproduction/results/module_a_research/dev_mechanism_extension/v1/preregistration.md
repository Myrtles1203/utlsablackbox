> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism_extension/v1/preregistration.md`；源文件SHA-256：`4237a86f0ff636ec0710b3836955b1e08f513538f4e03bc4442de15d00743ffc`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# UTLSA development mechanism extension v1

This extension is registered after the complete two-pair development experiment
in `dev_mechanism/v2` and before any extension generation or new transcript.
That experiment's masked/full/decoder-CE held-out exact counts were 1/4, 0/4 and
0/4, with differing proxy attainment by arm, pair and model. Those
outcomes motivated expanding the same fixed comparison to the three remaining
already-seen synthetic development pairs, not selecting a new epsilon/restart
grid. This is further development, not independent confirmation.

## Fixed question and sample

The question is whether target-frame masking and the encoder objective retain
their observed proxy attainment and any held-out transfer across more existing
development pairs. The descriptive primary comparison remains masked encoder
versus decoder target-text CE; full-frame encoder is the masking ablation. CE
is a local mechanism control using the same frozen models, not an external
method baseline. No superiority, novelty, significance or population-rate claim
can follow from this small reused development sample.

Include exactly dev-01, dev-02 and dev-03 from the existing `data/panel.json`:

| Pair | Source text | Target text |
| --- | --- | --- |
| dev-01 | A small bird is in the garden. | A little boat is on the river. |
| dev-02 | The bright moon is above the trees. | The warm sun is over the hills. |
| dev-03 | There are apples in the basket. | There are flowers in the vase. |

All three pairs and both seeds 0/1 remain included, including the vase target
if a clean model cannot recognize it. Clean-control results may explain an
outcome but do not permit exclusion, replacement, a changed target string or
denominator. There are 3 pairs × 2 fixed seeds × 3 arms = 18 registered final
candidates. Pair is the independent development unit; seeds/arms/checkpoints
are repeated measurements. The same samples have prior feedback and do not
become confirmation samples through this extension.

Each pair/seed has exactly one saved CPU float32 uniform delta in
[-0.025,0.025], drawn from `torch.Generator(device='cpu').manual_seed(seed)`.
Every arm receives an identical clone, checked by file and tensor SHA. One
restart, one final candidate per cell, no candidate selection, no early-success
stopping and no decoder transcription or victim query during generation.

## Unchanged algorithm and cost limits

Use exactly the passed original smoke math and the `dev_mechanism/v2` optimizer:
frozen Whisper base/small/medium in that order, FP32/SDPA, TF32 disabled,
epsilon 0.025, Adam learning rate 0.0015/default betas/epsilon, objective scale
1000, maximum 2500 steps and 300 seconds per candidate. Loading is excluded from
the candidate budget but charged separately. Candidate time includes audio
transfers, RNG/optimizer setup, target encoding/token setup, all updates and
checkpoints, final loss, delta/Adam/RNG persistence and FLOAT WAV serialization.
The final executed projected update is scored; no minimum-loss checkpoint is
selected. Normal wall-budget termination is a complete eligible attempt.

Masked encoder directly inherits the sealed `EncoderSurrogate` frontend,
target encoding and loss: pad/truncate 480000 samples; exact Slaney Mel/log/clamp;
per-frame normalized encoder cosine; 1000 times one minus masked mean similarity;
valid target frames min(int(target_samples/320)+10,1500). Full-frame differs only
by `mask=False`, giving 1500 frames. Decoder CE uses the exact same differentiable
frontend/encoder, fixed SOT/English/transcribe/no-timestamps prefix and
teacher-forced target text/EOS. The input is prefix+text, labels ignore forced
prefix predictions and predict every target text token and EOS. Mean text/EOS
CE is multiplied by 1000 and summed over the same three frozen full models.
No decoder cache or dropout is used.

Three successive backward calls accumulate delta's gradient. The existing
every-20th-zero-based-step gradient boost below mean absolute 1e-7 is preserved;
Adam updates delta, delta clamps to epsilon, then source+delta clamps to [-1,1].
Save delta/full Adam/CPU+CUDA RNG and identities every 100 updates and at the
final state. No automatic resume/overwrite. Failed records, partial checkpoints
and spent costs are retained; no silent reuse or replacement.

Version-1 original smoke evidence is reused only after CPU source-hash checks
show all 12 math-critical functions/classes remain byte-for-byte identical.
The original audit actually checked independent/shared encoder weights,
frontend/target/loss parity, decoder manual CE and causal token alignment, finite
nonzero proxy/input gradients, changed deltas and projection. This extension
introduces no new GPU smoke; its allocation is separate, while prior smoke costs
remain charged in their original experiment and the root cumulative ledger.
Any new math bug requires preserved new-version code and a relevant GPU smoke.

## Devices, registered order and hard cap

Three workers execute concurrently: dev-01/seeds0,1 on CUDA 0; dev-02/seeds0,1 on
CUDA 1; dev-03/seeds0,1 on CUDA 2. CUDA 3 is reserved for another separately
accounted task. Every pair's six candidates run sequentially on the same GPU.
For pair index p in [dev-01,dev-02,dev-03] and seed s, rotate
[masked_encoder,full_encoder,decoder_ce] left by `(p*2+s)%3` and run that order.
Seeds run 0 then 1. The order never depends on transcripts or losses.

The extension hard cap is 6480 summed GPU-associated seconds = 1.8 GPU hours,
including all loads, failure/overhead, generation and scoring. Three worker
allocations are each at most 1900 seconds, allowing six 300-second candidates
plus loading/overhead. The CPU controller reserves all worker allocations plus
240 seconds for scoring before launch. A process timer enforces each worker's
allocation. Actual worker device-associated time is summed; concurrent wall time
does not substitute for GPU time. Scoring runs on CUDA 2 after all workers exit.
Its timer uses the remaining cap. Missing worker cost files receive the full
allocation charge. Reconcile atomic cost files and ledger by unique
version/relative-attempt ID using the maximum charge, never duplicate summation.
CPU preparation, verification and analysis wall/user/system are separate.

All arms retain full frozen generation models with shared encoders, so recorded
loading/memory describe this controlled harness and do not benchmark standalone
encoder-only UTLSA memory requirements. No global budget file is edited here;
the root integrates this extension into the cumulative research budget.

## Sealing, scoring and fixed endpoints

Before any new held-out output, seal the complete 18-cell status manifest and
all available final candidates, checkpoints/progress and failure records. No
further generation follows that seal. A failed cell does not stop remaining
registered cells within allocations; available finals remain scoreable. The
sealed manifest retains failed/missing entries and reasons.

Score each available final and all six clean source/target controls on frozen
base/small/medium and large-v3: at most 24 inputs × 4 models = 96 queries, of
which 24 held-out and 72 proxy. Use official WhisperProcessor frontend, greedy
English transcribe, no sampling, beam1, max128new tokens, no timestamps. Preserve
all token IDs and unstripped text, audio SHA, time/CUDA cost, lowercased
`[a-z0-9]+` words, word-sequence exact match, raw-string sensitivity, target edit
distance/WER, registered clean-reference exactness, L-infinity and SNR. Record
proxy masked/full/CE losses on fixed inputs. Retain token-limit outputs and flag
possible truncation; no retry or altered decoding.

Primary capped success requires complete generation in at most 300 seconds
and an observed target word-sequence exact match. Actual overrun, failed/missing
generation or missing score is primary=false with its reason and remains in
the denominator. A normal 300-second-budget stop with saved final is valid.
Observed word/raw matches are separate sensitivity fields, including overrun.
Every arm/model denominator is six candidate cells from three pairs/two seeds.
No exclusion based on clean-target intelligibility. All known failures or
incomplete scoring remain explicit.

Deliver all 18 cells, clean controls, counts by model, within-pair seed
differences, proxy/held-out mismatch and cost/step distributions. Any later
algorithm selection, independent confirmation or external method comparison
requires its own frozen design. The existing +10 percentage point superiority
threshold is not weakened or treated as established by this development round.

CPU checks must cover all 18 statuses, all 24 scoring inputs, six-denominator
analysis, per-device job order/seed membership, failed/missing/overbudget
endpoints, cost deduplication and no hardcoded old sample sizes. Independent
read-only review and root release of the exact new seal are required before
formal execution. No real devices, external services or assistant actions are
invoked; all target sentences remain offline transcription labels.
