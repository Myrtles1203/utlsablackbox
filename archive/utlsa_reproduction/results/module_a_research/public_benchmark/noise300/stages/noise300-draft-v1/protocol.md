> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise300/stages/noise300-draft-v1/protocol.md`；源文件SHA-256：`5e00d9a415cbd57b43699815822a58ac33481723f7296bbc7f124d371b0fef6d`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# noise300 CPU draft — RGE-sharedWhisper-noise0-300-v1

Status: CPU preparation only; not root-frozen and not released for GPU execution.
No GPU reservation, release, model load, download, generation, or ASR is authorized
by this document. A later root release must bind the exact input seal and an
independent approved review. Existing A18, E2, E3 and their protocols remain intact.

This is an exploratory follow-up chosen after seeing E3: on the two old dev pairs
at20 updates, removing noise improved clean CE more, while the fixed original-noise
bank favored original noise; all12 proxy decodes missed. That motivates a bounded
test of reachability under the original time allowance. It establishes neither
baseline competence nor transfer. It is not an operation-equivalent reproduction
of the author's heterogeneous ASR implementation.

## Fixed inputs and the single change

Use every original A18 dev pair, `public-dev-01` through `public-dev-06`, in the
original pair order: indices0–2 in block0, indices3–5 in block1. Source/target WAV
bytes, six distinct speakers, target texts/tokens, proxy identities base/small/
medium, seed0 and epsilon.025 are copied from the sealed `runner/stages/dev-v1`.
No test data is touched; clean-target recognition errors never justify exclusion.
The original RGE method's rotated order index is retained in trajectory identity;
execution contains one new method per pair, serially, with no arm reordering.

The new method key is `rge_noise0`; the variant ID is
`RGE-sharedWhisper-noise0-300-v1`. `noise_backend.Noise0Adapter` delegates directly
to the frozen `rge_adapter.RGEAdapter` and `EnsembleConfig(noise_amplitude=0)`.
Relative to original RGE, the sole inner optimizer/config change is
`noise_amplitude: 4000/32768 -> 0`. Dropout p.5, m5, all3×5 actual gradients,
mean-absolute-gradient normalization, per-proxy momentum1, uniform random proxy
selection, sign-Adam descent lr100/32768 and its original parameters are unchanged.
The original proper differentiation through dropout(source+delta) is retained.
No noise/dropout/lr/temperature/step grid or extra optimization loss is introduced.

CPU prepare loads each sealed original pristine RGE state and compares the entire
new inner state to its copy with that single config edit. Source/candidate tensors,
zero delta, Adam m/v, proxy momenta, progress/call counters, names, seed, CPU
augmentation RNG and Python selection RNG must match exactly. The outer state
carries the new method/version and wraps the original schema; the inner method
stays `rge` because the frozen optimizer branches on that field. Reload rejects
wrong outer identity, config or progress. `uniform_(0,0)` is still called by the
unchanged adapter. Its RNG consumption must match the original-amplitude call, so
dropout-mask and selected-proxy streams stay paired across noise conditions.

## Original time, cutoff, persistence, and recovery contract

The wrapper calls the exact frozen A18 `run_trajectory` function. It does not call
E3's fixed20 runner or copy the optimizer. FP32, SDPA, TF32off, four CPU threads,
sealed decoder-CE objective (CE×1000), token setup, synchronization, common reserve,
5s checkpoint cadence/cutoff protection, full state + FLOAT WAV commits and the
Linf/[-1,1] intersection projection remain the original A18 implementation.
There is no fixed step count or new clean/bank CE evaluation. A training augmented
loss is not a clean CE measurement.

Each trajectory has the original300s cumulative clock including its input read,
target setup, optimization, synchronization and commits. At100/200/300s choose
the last completed, fully committed positive-step candidate at or before the
cutoff, never a best-loss checkpoint. All partial work/calls and save costs remain
logged. One-time imports and bulk model loads are included in the enclosing job.

Proposed device is GPU3, serial blocks with one shared cap1080s each, plus one
shared720s scoring cap: at most2880s=.8 GPUh in the plan. These caps include all
imports, loading, setup, generation, I/O, evaluation, failures and process closure.
The byte-identical local copy of A18 `guard.py` watches the process group and runs
this directory's entry point. Root release/reservation is a separate later action.
No public budget ledger is written here during CPU preparation.

Unique-job cost uses max(internal, independent external), then sums distinct jobs;
nested phase times and144 historical read costs are not added again. CPU user/
system are taken once from the independent external record. The wrapper additionally
subtracts this max-job accounting from each released mode/block's remaining cap.
Blind recovery receives only remaining time, never another full cap; <=1s refuses
a new worker. A18 recovery restores the latest valid full state, including both
adapter RNGs, global RNG and save/duration history, and charges lost work from the
closed external clock. Normally closed/algorithm-failed trajectories do not retry.
No external clock may stay open during recovery or permit duplicate workers.

Status/candidate eligibility follows the frozen A18 resolver. A completed budget
with an eligible candidate remains scoreable. A known failure retains its reason
and endpoint status; externally interrupted/not-started endpoints remain unknown
until their cutoff is actually closed. Partial pre-cutoff commits are not claimed
as completed later endpoints. A score/readout outage is unknown, not a generated
miss. The inherited A18 generic registered-resource failure label is preserved;
raw exceptions are retained for audit rather than asserting an OOM root cause.
Explicit CPU `recover --seal-unknown` irreversibly closes the fixed matrix with
unknown cells only after root decides no further authorized recovery will occur;
it does not fabricate missing waveform candidates or reset a time allocation.

## Fixed readout and reporting

There are6 new trajectories,18 planned endpoint candidates and72 planned new
four-model reads:54 proxy and18 large-v3. All six trajectory outcomes, all18
endpoint rows and every available candidate are uniformly sealed before the first
new decode. Generation is immutable thereafter. The exact frozen A18 scorer,
model identities and decoding settings are reused: English transcription, greedy,
beam1, no sampling, max128 new tokens, no timestamps. No new clean-control reads.
Missing generation/readout slots stay in the fixed matrix. Completed decodes are
not repeated on recovery; all actual query starts, including unfinished ones,
remain charged even when actual attempts exceed planned slots.

Import original RGE72 and original UTLSA72 endpoint rows only from the fixed final
`runner/stages/dev-v1/scoring/recovery-003.json` (144 rows). They are preserved
verbatim with source SHA/cost provenance and cause zero additional query/cost
charge here. Original DGWE and clean controls remain in the unchanged A18 output;
they are not rerun. The descriptive three-method matrix therefore has216 rows.

`report.py` independently rechecks original regex words `[a-z0-9]+` over the whole
sentence and explicit truncation for complete reads, preserving failed=false and
infrastructure-unknown=null. It lists hits/known misses/unknowns with denominator6
for every method, endpoint and model, plus per-pair raw rows and actual new cost.
The fixed sampling unit is one source-target pair; three proxy outcomes within a
pair are related observations. There is no CI, new ASR statistic, or confirmation
gate. This is an exploratory same-budget dev result, with the original results
retained, not evidence from an untouched confirmation sample.

The predeclared branch rule uses only this variant's300s three-proxy readouts on
all six pairs. If any is unknown, report incomplete and do not claim all misses.
If all are known and all miss, stop this noise0 baseline branch with no further
dropout/lr/temperature scan. If any proxy hits, report the entire fixed matrix,
including large-v3, constraints, runtime and failures; do not automatically start
confirmation. No candidate, pair, seed or endpoint may be selected using large-v3.

## CPU evidence and provenance

`runner.py prepare` verifies the original seal, model fingerprints/small-file
dependencies and exact original environment without loading model weights or
rehashing large weights. Required interpreter is
`$WORKSPACE/TriShardBench/.venv/bin/python`:
Python3.12.12, torch2.6.0+cu124, transformers4.51.3, torchaudio2.6.0+cu124,
NumPy2.5.2, soundfile.13.1, as checked against sealed A18 environment.
Other temporary environments (including torch2.9.1) are not validation evidence.

Focused CPU checks cover all six exact initializer comparisons, full-state restore,
RNG/selection pairing under both amplitudes, adapter identity rejection, original
runtime/objective/scorer/guard linkage, 6/18/72+144 mapping, cutoff/known/unknown
scoring boundaries and max-job/remaining-cap routing. Previously validated lower
level fsync/ASR suites are not mechanically repeated. Commands, outputs, elapsed
wall/user/system times, source SHA and any failed precheck originals are kept in
this directory. Input seals are CPU draft artifacts; later review and freeze belong
to root. GPU cost in this preparation is zero.
