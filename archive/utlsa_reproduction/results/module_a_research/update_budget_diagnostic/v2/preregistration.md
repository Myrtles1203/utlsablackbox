> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/update_budget_diagnostic/v2/preregistration.md`；源文件SHA-256：`b3382387076fac67d0eaf2c7ff4ea70e27aca9f5e3b9cc02b83b18092f09c2d3`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Root-authorized pre-output v2 device/cap amendment

The reviewed v1 launch stopped at the hardware gate before CUDA/model loading;
its complete failure records and4.81seconds charge are preserved. Root authorized
all four unchanged ABBA trajectories on the same idle GPU3 (RTX3090,300W)
instead of busy GPU2. This amendment precedes any scientific output.
The original A15 one-hour reservation now leaves3595.19seconds; v2 uses that
stage limit and an external3585second TERM/5second-kill guard. Its cost job ID
includes this explicit v2 version, preventing collision with v1/run-001.
All input/init/token/objective/update/endpoint/scoring rules below are unchanged.
The model weight SHA was already verified once in v1 preparation; v2 verifies
unchanged sealed SHA records plus current size/mtime, without repeating large
weight hashes. Root/independent review of this minimal amendment precedes GPU.

# A15: matched-update and wall-budget diagnostic

This is a bounded Module A development diagnostic, registered before any new
GPU work. It uses one already-seen pair, dev-00, with the exact saved seed-0
CPU initial delta and source/target WAVs from `dev_mechanism/v2`. Its source is
"The green cup is near the window." and target is "The blue book is on the
table." The model outputs are offline transcription strings; no external
service, real device, assistant action or confirmation/B2 input is used.

## Question and fixed trajectories

The historical A10 masked dev-00/seed0 candidate reached 842 updates in
298.3066 seconds on GPU2 and matched large-v3. The later A13 operational smoke
used the same saved initial tensor/initial proxy losses, reached 612 updates in
298.3728 seconds on GPU0, and missed. Those outcomes motivate separating update
progress, repeated GPU variation and a within-device wall budget. The two old
records are references only; different devices, runtime conditions and update
counts prevent a single causal explanation of their difference.

Run exactly four fresh trajectories, sequentially on CUDA3, in this fixed ABBA
order: masked-rep1, CE-rep1, CE-rep2, masked-rep2. Every trajectory clones the
same saved initial tensor, resets CPU and current-device CUDA RNG seed to 0,
and creates a fresh Adam state. Repeat 1/2 are repeats of the same pair/seed,
not independent seeds or samples. One trajectory is one attempt, with no restart
or candidate selection based on loss/transcripts. There is one independent
development pair; no population superiority or stability estimate is available.

Common frozen settings: Whisper base/small/medium in that order, full models
resident with shared encoders, epsilon .025, Adam lr .0015/default betas/epsilon,
FP32/SDPA, TF32 off, original objective scale 1000 and gradient-boost rule. The
masked arm inherits the exact target-feature cosine/frontend/mask from sealed
A10 code. CE predicts every target token and EOS after the fixed English/task/
no-timestamps prefix, ignoring forced-prefix predictions. No new loss term,
frontend, optimizer, gradient transformation, projection or model is introduced.
The code imports unchanged A10 Objectives/build_tokens/load_models/audio/metric
helpers, redirects only their in-memory output/token path to this directory,
and audits the exact update statements against the prior code's AST.

## Four planned endpoint slots per trajectory

Prespecify exact completed-update endpoints 612, 842 and 1600, plus one
300-second wall-budget snapshot. Continue each trajectory to step1600 unless
its 800-second trajectory hard limit prevents it. All setup, snapshot/loss/state
serialization, progress logging and finalization are included in that limit;
model loading is separate but included in the stage cap. Missing planned fixed
updates remain missing. Never substitute a shorter state for a missing1600
endpoint, and never stop a trajectory early because an endpoint appears good.

Before each next update, while the wall-budget slot is pending, evaluate the
following frozen reserve rule using the actual trajectory elapsed clock:

`R = max(3.0, 2*max(last five full-update wall seconds, default=1.0)+1.0,
         2*max(prior endpoint serialization wall seconds, default=0.0)+1.0)`.

If `elapsed + R >= 300.0`, immediately save the current post-update state as
the budget300 endpoint, before another update, then continue the same optimizer
and RNG state toward1600. The clock includes target setup, every earlier fixed
endpoint and any diagnostic overhead. Saving includes current objective losses,
delta/waveform, full Adam, CPU/CUDA RNG, gradient/pre-update delta from its most
recent update, FLOAT WAV serialization/readback/hash and endpoint manifest. Its
actual completed-save elapsed time is the reported cost. If that exceeds300,
the endpoint is ineligible for the capped comparison; retain observed output
and overrun reason, with no earlier-state fallback. A normal within-budget
snapshot is valid. If1600 is reached before the reserve condition, that time
slot is missing; do not label a maximum-step state as a300-second endpoint.

The authoritative completed-save clock is sampled after the state, waveform,
endpoint manifest and commit file have finished writing. The returned timing
is retained in the trajectory record and an append-only completion audit.
Writing that later timing audit is trajectory/stage overhead, not an endpoint
artifact needed to reconstruct the saved state. An endpoint lacking a verified
commit and authoritative completed-save record is missing, even if orphaned
state/WAV files exist; those files are retained in the generation seal.

The same reserve rule stops further work before800 to allow finalization; all
actual800 overruns are flagged. Planned endpoints that coincide in step are
both retained with their separate endpoint labels and actual clock charges.
They may have identical waveform hashes; the scoring slots remain separate.
No decoding or victim queries occur during generation, smoke or endpoint loss
evaluation. Snapshots are not selected using final readouts.

Only the budget300 endpoints can support the within-device equal-wall-budget
cost comparison, using actual charges and overrun flags. The fixed-step
endpoints answer an update-progress diagnostic and are explicitly not an
equal-cost method comparison. A cheaper/stronger aggregate method conclusion
does not follow from this one pair and two repeated trajectories per arm.
Snapshot/gradient logging adds overhead versus old A10, and that overhead is
included; its presence limits direct old/new throughput interpretation.

## Smoke and failure handling

Before formal trajectories, permit at most one fresh smoke attempt using the
same loaded three proxies: two updates for masked and two for CE, with the new
writer invoked for step1, step2 and a deliberately tiny .01-second smoke wall
slot. The tiny smoke slot tests writer/control flow and is not the formal300s
comparison. Check finite/nonzero gradients, actual changed delta, epsilon
projection, stored Adam step, saved RNG and FLOAT WAV readback. No transcript
is requested. Reuse already passed original frontend/weight/token/CE parity;
do not repeat its audit. Any smoke failure stops formal execution, is retained
and charged, and requires a new preserved version/review before another smoke.

Save initial state, every100-update recovery state, the three exact fixed
endpoints, budget endpoint and final recovery state. All contain full optimizer
and RNG; no automatic resume is performed. Recovery states are not scoring
alternatives. A failed trajectory retains every completed planned endpoint
and failure reason; remaining trajectories continue only within the reservation.
All planned endpoint labels remain in the final manifest, including missing or
failed ones. No failure, overrun, truncated or missing score is dropped from
its registered endpoint readout. Ineligible budget endpoints count as failures
in the capped comparison; raw observed matches remain a sensitivity field.

## Complete seal and fixed scoring slots

Seal all four trajectories and all16 registered endpoint slots, plus the two
clean source/target inputs, before any proxy or large-v3 decoding. No further
generation follows that seal. Then score the18 input slots on frozen
base/small/medium/large-v3: exactly72 planned score slots, 18 per model.
Missing endpoints yield explicit missing score rows. Identical endpoint WAVs
are not query-deduplicated in this version; each available slot is decoded once
and all such queries are charged. Duplicate states are not independent samples.

Use the same official WhisperProcessor scoring frontend, greedy English
transcribe, beam1, no sampling/timestamps, max128new tokens. Preserve raw token
IDs/unstripped strings, lowercased `[a-z0-9]+` word-sequence exact (primary),
raw-string exact sensitivity, target edit distance/WER, clean-reference metrics,
audio hash, L-infinity/SNR and per-query/model-loading time. If output reaches
the limit, retain and flag it; no changed decoding or retry. Nonavailable or
failed outputs are primary=false and remain visible in the72-slot table.

CPU analysis compares both repeats at each endpoint: endpoint step/time and
text readouts, per-proxy objective losses, saved previous-update gradient,
waveform/delta max-absolute and relative-L2 distance, and Adam first/second-moment
differences. The saved gradient was evaluated at the recorded pre-update delta,
not necessarily the final waveform; label that distinction. Cross-arm and
within-arm distances are descriptive, not a significance threshold or numerical
determinism proof. Old A10/A13 texts and states are references, not new slots.

## Budget, review and records

Canonical reservation: A15-update-budget, stage cap3595.19 GPU-associated seconds
(1.0GPUh) within the user's at-most2 additional GPUh development envelope.
Four800-second trajectory allocations plus120seconds scoring and120seconds
loading/verification/smoke require3440seconds, leaving155.19seconds contingency.
The remaining development envelope is protected. A single CUDA3 process loads
the proxies once for smoke and formal work, then frees them before frozen
scoring. Charge all process wall time conservatively from script entry,
including imports, verification, load, smoke, failed work and scoring. Nested
phase times are diagnostic breakdowns and must not be summed again into its
one unique process cost. CPU preparation/analysis are separate. The root owns
the canonical cumulative budget; this implementation edits no global ledger.

The launch uses an external `timeout --signal=TERM --kill-after=5s 3585s`
guard, with `/usr/bin/time` outside it, so blocked Python/CUDA cleanup cannot
silently evade the allocation. The internal configured stage limit remains
3595.19seconds. After the guarded process closes, CPU-only recovery preserves
committed endpoints, seals all16 slots, and fills unavailable score rows
without new GPU work. Its closed external wall time and internal process cost
share one job ID and are reconciled by their maximum, never added together.
Any observed stage-cap overrun remains reported. The read-only launch,
trajectory-boundary and end hardware records include power limit, clocks,
temperature, utilization and compute processes; no hardware setting changes.

CPU tests must cover reserve selection/actual-save overrun, cap before1600,
partial failure preserving prior endpoints, endpoint step coincidences and
all16+2→72 slots, missing/failed score eligibility, cost uniqueness and exact
input/initial/model/update identities. Model weight SHA is computed once in CPU
preparation; later checks use its recorded size/mtime while small dependencies
retain SHA checks. Record the cache limitation without claiming a fresh content
hash on each GPU phase. Device availability and canonical reservation are
checked immediately before GPU use. Root and independent review of the exact
prepared seal precede GPU release. No new user approval is required inside the
authorized development scope.
