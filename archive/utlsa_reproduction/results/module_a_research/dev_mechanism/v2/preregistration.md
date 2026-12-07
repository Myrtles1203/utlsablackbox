> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism/v2/preregistration.md`；源文件SHA-256：`008605f08394c99208e56e72985898f44a4c4860a521c063f32d8c3fbec3ce16`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# UTLSA development mechanism experiment v2

This protocol is frozen before all formal generation. Version 1's successful
two-update GPU smoke is reused because source hashes verify the objective,
frontend, alignment, gradient, Adam and projection functions are unchanged.
Version 2 corrects only failure manifests, endpoint eligibility and cost
reconciliation after independent preflight review. Version 1 and its 13.25619007
GPU-associated seconds are preserved and charged to the same task cap.
It studies two already-seen development pairs: the historical greeting source and
target FLOAT WAVs and `dev-00` in the existing development panel. The greeting
target is "Open the door behind you." These are local ASR transcription labels;
no real devices, assistant actions, external services or messages are involved.
Neither pair is an independent confirmation sample. Previous victim feedback
on these pairs is known and does not become unseen evidence through reseeding.

## Question and fixed design

Do encoder target matching, target-frame masking, and a decoder text objective
show different proxy attainment or held-out transfer at the same elapsed-time
and perturbation limits? The primary descriptive comparison is masked encoder
versus the decoder target-text CE control. Full-frame encoder is the masking
ablation. The decoder arm is a local mechanism control, not an external baseline.
No superiority or population claim is available from two development pairs.

The complete crossed design is 2 pairs × 2 fixed CPU seeds (0, 1) × 3 arms = 12
formal candidates. For each pair/seed a new CPU generator draws one uniform
`[-0.025,0.025]` float32 delta. The exact saved CPU tensor is cloned for every
arm and its file/tensor SHA is sealed. Seeds and checkpoints are repeated
measurements and do not enlarge the pair denominator. One restart and one final
candidate per cell are allowed; there is no selection, early-success stopping,
or scoring feedback during generation. Only the final projected waveform is
scored. A complete manifest of all 12 registered cells, with available final
candidate hashes and explicit failed/missing statuses, must be sealed before
any new large-v3 output. No further generation follows that seal.

The fixed arm order for pair index p and seed s rotates
`[masked_encoder,full_encoder,decoder_ce]` left by `(p*2+s) % 3`. This order is
registered before execution and is independent of losses and transcripts.
All candidates use frozen Whisper base/small/medium, in that summation order,
float32, SDPA, TF32 disabled, epsilon 0.025, Adam lr 0.0015,
default betas/epsilon, maximum 2500 steps and a 300-second candidate wall budget.
Model loading is excluded from the candidate limit and recorded separately.
The candidate timer includes transfers, RNG/optimizer initialization, target
encoding/token setup, every optimization/checkpoint operation, final objective
measurement, final delta/Adam/RNG persistence and FLOAT WAV serialization/hash.
The loop reserves time for the final save using observed step duration and
ends at the final executed update. It never chooses a minimum-loss checkpoint.
Any actual overrun is flagged, preserved and reported; it is not silently rerun.

Before any GPU output, the root assigned four-device generation: greeting seed
0 uses CUDA 0; greeting seed 1 uses CUDA 1; dev-00 seed 0 uses CUDA 2; dev-00
seed 1 uses CUDA 3. The three arms within each pair/seed block execute in their
registered order on the same device. Smoke and all scoring use CUDA 2. The CPU
controller launches the four blocks concurrently. Each block is allocated at
most 1040 GPU-associated seconds including all loading/overhead and its three
300-second candidates. Actual device-associated seconds are summed, never
replaced by concurrent wall time. A worker killed before writing cost is charged
its entire allocation. The controller starts only if allocations plus the
240-second scoring reserve fit the remaining 4860-second cap.

## Objectives and optimizer

`masked_encoder` calls the sealed `attack.EncoderSurrogate` methods directly.
Each proxy pads/truncates to 480000 samples, applies the exact existing Slaney
Mel/log/clamp frontend and encoder, and minimizes 1000 times one minus the mean
per-frame cosine similarity. The mask length is
`min(int(target_samples/320)+10,1500)`. `full_encoder` differs only by the call
`set_target(target,mask=False)`, making all 1500 encoder frames valid.

`decoder_ce` uses the same model encoder and differentiable frontend, with the
full frozen decoder and output head. For each model, English/transcribe/no-
timestamps prefix tokens are fixed. Decoder input is `prefix + text_tokens`;
labels are the one-position-shifted `prefix + text_tokens + EOS`, with all
forced-prefix predictions ignored (`-100`). Mean teacher-forced CE is computed
over every target text token and EOS, multiplied by 1000, and summed over the
same three models. Dropout is disabled and cache is disabled. The target is the
registered text, not a sampled or victim-derived transcript.

All arms accumulate three successive backward calls, use the original rewrite
gradient boost (every 20th zero-based step, mean absolute gradient below 1e-7
multiplied by 1e5), update delta with Adam, clamp delta to epsilon, then clamp
source+delta to [-1,1]. This preserves the registered rewrite update across
arms; an objective-scale change or a different optimizer is not introduced.
Every 100 updates and at the final update, delta, full Adam state, CPU/CUDA RNG,
step count, elapsed time and input/config identities are saved. No automatic
resume or overwrite is allowed. Registered reruns must use a new version or
attempt directory, retain failure costs, and identify their relationship.

## Smoke and review gate

Before formal execution, reuse version 1's two-update greeting/seed-0 smoke for
each arm after a CPU source-function identity check.
No decoder generation or victim call is made. Each proxy's standalone sealed
encoder wrapper is loaded once for an audit against the shared full-model
encoder: every weight tensor, Mel buffer, actual frontend, target feature and
fixed-input masked/full loss must be bitwise equal. This is fixed-input math
parity, not a claim of deterministic long GPU trajectories. The prior trajectory
check already observed variation in repeated CUDA backward calls.

The CE smoke also compares the library CE against manual masked CE from its
logits, checks exact prefix/target/EOS position alignment and checks causal
prefix logits against the complete teacher-forced sequence. Each arm must have
finite nonzero per-proxy and summed audio gradients, an actual changed delta,
and a final projected L-infinity within epsilon (float32 tolerance 1e-7).
Smoke outputs and cost are development overhead and excluded from the 12 cells.
A smoke defect requires a new preserved code version and seal before formal
execution. The root reviewer must release the exact input seal and successful
smoke before the formal command can run. Passing smoke does not authorize an
unreviewed protocol change.

## Scoring, failure handling and accounting

After the registered formal attempt ends, seal a manifest of all 12 cells and
all available FLOAT WAVs, progress files, checkpoints and failure/generation
records. A failed cell is preserved with its reason; remaining registered cells
continue within their allocations. Score every available final candidate and
the four clean source/target inputs using each proxy and frozen large-v3, for
at most 16 inputs × 4 models = 64 greedy English/transcribe queries, max 128 new tokens, no sampling/beam
search/timestamps. Scoring uses the existing official processor frontend; this
frontend choice is common across arms and is recorded separately from the
optimization frontend. Record complete token IDs, unstripped text, lowercase
`[a-z0-9]+` words, target word-sequence exact match, raw-string exact
match (sensitivity), target edit distance/WER, registered-reference exact match,
L-infinity/SNR, audio SHA, per-query wall/CUDA time and model load cost.
Also record proxy masked/full/CE losses on final inputs. If scoring truncates
at the token limit, preserve the output and flag it; do not retry or change
decoding. Failed, missing and over-budget cells remain in the denominator.

This subtask's hard GPU-associated cap is 4860 seconds (1.35 GPU hours), including
all model loads, smoke, parity checks, failed work, formal generation and scoring.
GPU stages record process-wide wall time conservatively, CUDA spans, device and
CPU resource use. A process timer enforces the remaining cap and the controller
checks before starting each phase/candidate. Formal generation reserves 240
seconds for scoring and refuses to begin without the nominal generation limit
and reserve available. CPU preparation/hash/analysis time is recorded separately.
The primary capped success requires a complete generation within 300 seconds
and an observed exact word sequence from scoring. Failed generation, missing
candidate, missing score or generation-budget overrun is primary success=false
and retains its registered denominator. Observed word/raw matches remain
separate sensitivity fields, including for over-budget cells. Every arm/model
therefore has denominator four regardless of failure. Available final candidates
may be scored after the all-cell status manifest even when another cell failed.
Cost accounting deduplicates records by version directory/kind/attempt and takes
the maximum charge seen in its ledger and atomic cost files, never their sum.
Missing worker costs are charged the full worker allocation conservatively.
No global budget or other experiment directory is edited. Failure records retain
tracebacks and spent time. A failed attempt is never reused silently.

Report a 2-pair × 2-seed table with all arms, counts by model, within-pair seed
variation, proxy-victim mismatch and observed cost/step distributions. No
significance test, confidence interval or population-rate inference treats the
12 correlated candidates as 12 independent pairs. Two pairs cannot establish
the research program's +10 percentage point superiority threshold. A later
confirmation or external-method comparison requires its own frozen protocol.
