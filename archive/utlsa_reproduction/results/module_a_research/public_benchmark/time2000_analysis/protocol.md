> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_analysis/protocol.md`；源文件SHA-256：`b05d1cde0d312ddf4f1a69b9135641d409aa8c450b9227fe92c1cd602c287285`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Time-calibrated public-development analysis — prospective draft

Written before any new time2000 ASR output. Analysis owns only this directory;
it does not change execution, candidates, budgets or old sealed artifacts. The
prospective protocol below is now implemented by `driver.py` against the exact
actual primary192 source in `binding_primary_rge_v1.json`. Complete actual
time_tau is bound, while final candidate/canonical score SHA values remain
pending. Preparation does not read live anchor jobs, tensor states or new ASR
outputs. No plots, model inference, dataset selection or downloads occur.

## Design and scope

The fixed six already-seen LibriSpeech development source–target pairs remain
the only comparison units. The primary contrast is original `utlsa` versus
original `rge`. `rge_noise0` cannot replace RGE on the basis of new large-v3
results. This is exploratory development on known pairs, not independent
confirmation or a population sample.

The user has chosen to retain the24GPUh global/15GPUh public-stage budget and
run and score this original UTLSA+RGE primary comparison first. The current
scope is **two methods × six pairs × four anchor labels(1000,1500,1800,2000) ×
four models(base,small,medium,large-v3)=192fixed score slots and48endpoint
cells**. `scope_contract_primary192.json` records this user/root scope decision.
Root has supplied the completed six-anchor actual source/time_tau and primary
execution input seal. Their exact hashes are in `binding_primary_rge_v1.json`;
final uniform candidate seal and score snapshot await separate root notification.

The previous all7/672-slot plan is an unexecuted draft, not this stage's missing
or failed results. DGWE, CE-sum, full-frame, union-window and RGE-noise0 are
explicitly deferred. If budget permits, later ablations require separate root
authorization, a separately frozen stage/manifest and supplementary analysis;
their original variant identities and feedback histories remain intact. They
must not be silently merged into this stage or alter its method set, fixed
six-pair denominator or primary contrast. Final analysis must bind the explicit
two-method frozen execution manifest and keep all192slots, including failures
and infrastructure unknowns. All six pairs and four anchor labels remain.

## Time and endpoint estimand

For pair i and anchor label k, the independent anchor clock gives additional
time T_ik through the complete UTLSA commit at that total update count. It
includes process entry/imports, validation, model loads, source I/O, full-state
restoration, target setup, optimization and complete saves, including authorized
lost-work/resumption accounting. The common nominal endpoint is300+T_ik.
The primary endpoint is k=2000. Comparator methods receive the same new-job
allowance T_i2000 and use the last fully committed candidate at or before each
T_ik. These are equal allowed new-job times, not equal consumed milliseconds or
equal gradient counts. Old actual prefix commits, shared old loads and unsaved
tails differed and remain in their original physical cost account.

Preserve each row's allowed cutoff, candidate completed-save time, committed
update count, consumed job time, cleanup reserve and unused allowance. Do not
substitute the candidate timestamp for actual resource consumption. Historical
300 nominal seconds and actual old costs appear in separate columns. Old300
fallback is eligible only under the producer's frozen normal-budget-closure
rule; fallback=true, start step and old candidate SHA must be explicit. An
infrastructure unknown cannot be converted to a successful fallback or miss.
The four endpoints are correlated repeated observations, not24 independent
pairs. Hardware/power and shared host concurrency limit throughput comparisons;
same-pair/card assignment comes from the frozen execution manifest.

## Metrics, failures and comparisons

Primary full-sentence word exact uses the original `[a-z0-9]+` lowercase token
sequence, with possibly-truncated decoding treated as an ineligible hit. Keep
the exact raw decoded string, token IDs, truncation flag, case/punctuation/raw
string exact sensitivity, full target WER and edit distance for every available
transcript. WER can exceed1. Never replace ASR text with the target/reference.
Recompute metrics independently from stored strings and reject disagreement
with producer metrics. For truncated text, retain text/WER/raw equality while
primary word-exact remains false; do not erase observed text.

Known numerical/algorithm failure is false, infrastructure unknown is null.
Complete readout with nonmatching text is false. Missing canonical slots are
a structural error until the producer recovers the complete matrix; analysis
must not quietly drop them or create unregistered replacement candidates.
Every method/model/time uses N=6, reporting observed hits, known misses and
unknowns. Hit-rate logical bounds are hits/6 to(hits+unknown)/6. The paired
UTLSA−RGE difference uses logical best/worst assignments of each unknown,
not a confidence interval. Report four known paired cells (both hit, UTLSA
only, RGE only, neither) and unknown pair count. Original-string sensitivity
uses the same six pairs and failure logic.

At all four endpoints report each proxy, joint all-three-proxy exact attainment,
and its four-cell association with large-v3 (both, proxy-only, victim-only,
neither, unknown). A false proxy makes joint attainment false; only three true
values make it true; otherwise it is unknown. Do not imply proxy success
guarantees held-out success. Preserve method/pair text trajectories, target
WER, source-reference metadata, saved updates, SNR/L∞ and available actual
forward/backward-start counts. No audio or state tensor reread is needed for
this metadata report; absent SNR/L∞ is explicitly pending metadata, not zero.

The primary displayed contrast is at the2000-anchor time. Other endpoints are
descriptive supplement; five other methods are deferred to separate stages.
Do not choose the best method,
seed, checkpoint, epsilon or target after seeing outputs. A peak exact count
or first-observed hit can describe only these four offline predesignated cuts;
label it accordingly, retaining all four values and unknowns. It is not the
true first successful update/time, an online stopping rule or a replacement
primary endpoint. No bootstrap/Wilson/CP/population CI, no degenerate zero-width
CI, no+10pp confirmation decision and no original development advancement
gate is run by this analyzer. Root owns subsequent research decisions.

## Identity and provenance

Before reading canonical scores, the later binding will require final frozen
execution input seal/config/pairs/time_tau, unified candidate seal, endpoint
manifest, score-slot manifest, canonical recovery snapshot and exact schema
version. Scientific keys are(pair_id,method,anchor_updates,model); slot IDs and
candidate SHA must agree through planned slots, canonical and candidate seal.
Input source/target SHA/text/speaker, original method/variant/arm and imported
initial/state/canonical identities come from frozen metadata, not directory-name
guesses. Report every source file read with SHA256. New method continuation
identity must retain original algorithm/variant and its old-stage provenance.
The bound analysis manifest itself is hashed; draft manifests are rejected by
the real analysis CLI. No actual binding is created before schema finalization.

An old300 result link preserves old canonical path/SHA/slot_id/candidate SHA.
It adds zero new queries, no duplicate physical job charge and no extra pair
to N. Original rows stay original; new method hits never rewrite old UTLSA.
All imported score rows are clearly source-linked rather than renamed as newly
decoded endpoints. Phase2 still plans a new read at each registered endpoint,
even when fallback/adjacent candidates share WAV bytes.

## Cost and output contract

Use actual closed job evidence only: each unique physical job is keyed by its
original job path/identity; charged GPU-associated seconds=max(external guard,
internal worker) once. Sum jobs across devices; never add nested setup/load/
save subphases again. Keep old public jobs, anchor/anchor-extension jobs, new
comparison jobs and scoring jobs separately, with all failed/interrupted work
and unsaved tails charged. The full resource-history union deduplicates any
job referenced in multiple imports; old query starts stay original cost.
Old cost_report/v2 is an immutable reference snapshot, not the new cumulative
budget ledger; later anchor costs must use actual closed metadata, not planning
rates. No global/stage budget is edited by this analyzer.

CPU user/system are external guard+children totals once and separate from GPUh.
Internal CPU can be audit metadata but is not added again. Allowed optimization
time, cleanup allowance, actual max-job consumption, candidate elapsed and
phase subcosts are distinct columns. Never allocate shared old loading/scoring
to individual methods without evidence. Future stage/global remaining balances
require a root-provided settled budget snapshot plus exact new-job deltas; they
cannot be inferred from nominal allocations or a guessed cap.

After final schema binding, the read-only driver will write only a new child
report directory: JSON, endpoint/slot/pair/paired/cost CSV, Markdown and command/
input SHA. No overwrite; missing/duplicate scientific keys or changed inputs
are errors. Actual source preparation contains a complete192-slot binding and
no scored outcomes. `schema_binding_draft.json` preserves the earlier draft;
real binding uses `binding_primary_rge_v1.json`. The driver takes explicit final
canonical/candidate hashes after scoring, rejects the known recovery-001
placeholder and verifies all raw string/token/query/metadata joins before
emitting results.
