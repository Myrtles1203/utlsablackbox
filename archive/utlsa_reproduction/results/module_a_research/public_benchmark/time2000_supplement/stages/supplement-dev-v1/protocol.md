> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement/stages/supplement-dev-v1/protocol.md`；源文件SHA-256：`7af406af83b9056d2a923d26193b4e605a1b25bcf4cf82c2ce73fd7928db4720`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Exploratory time-matched full-frame and CE supplement — CPU draft

This is a new harness version for two original E2 methods, `full_frame` then
`ce_sum`, after the primary UTLSA/RGE comparison is scored and its actual costs
settle. Root must separately decide affordability, prepare/freeze the exact
supplement stage, obtain independent review and release its budget. This draft
performs no actual preparation, GPU work, inference, reservation or budget write.
It does not alter the primary stage, old candidates, algorithm code or results.

The full proposed matrix is UTLSA/full_frame/ce_sum × six original pairs × anchor
labels1000/1500/1800/2000 × base/small/medium/large-v3:288 new reads,72 candidate
cells and12 new generation jobs. UTLSA contributes24 already sealed endpoint
candidates and no new optimization; its96 reads are explicitly repeated and
charged in this supplement. The two new methods contribute192 reads. RGE is
neither imported as a new optimizer state nor generated/scored in this stage.
Readouts from the primary stage are not imported as free queries. No method,
pair or endpoint may silently disappear for budget; a smaller actual scope needs
an explicit later manifest and review before generation.

Reference comparisons are UTLSA versus full_frame (effective encoder frames
versus all1500 frames) and UTLSA versus ce_sum (encoder feature objective versus
the original decoder CE objective). These are exploratory supplements using
previously observed development pairs and outcomes, with no formal+10point gate,
population advantage CI, confirmation claim or automatic next experiment.
There are six independent source-target pairs, not three independent proxies
per pair. Keep clean-target recognition problems and every fixed pair.

The stage uses the same final actual time_tau seal and unchanged pair/device
mapping:01/05 GPU0 and02/06 GPU1 at220W;03 GPU2 and04 GPU3 at300W. Each full_frame
and ce_sum trajectory restores its own original E2 nominal300s complete state,
including Adam, absolute step/boost, accumulated gradient and all global RNG.
Its frozen E2 LossAdapter/Objectives and original A15 update are obtained through
unchanged anchor.common.backend_for. Source/target/tokens, FP32/SDPA/TF32off,
initialization history, seed0, epsilon.025, learning rates, losses and projections
remain unchanged. Target caches rebuild before RNG restore. No parameter search.

The copied reviewed phase2 runtime/runner/guard are byte-identical to the source
SHAs in source_provenance.json. They import the new directory's shared module in
their own process; no old module globals or files are patched. Changes are
limited to scope/manifest/ownership and720s scoring cap, pruning unused optimizer
import pointers, and sealing provenance. The copied runner's original docstring
mentions672; actual matrices are derived and checked against frozen_manifest.json.
No optimizer, objective, deadline loop, save primitive, failure rule or query
worker was copied and edited as a new algorithm.

For every new trajectory, the actual new clock includes process entry/imports,
verification, loads, restore, target setup, optimization and full saves. Each
cutoff takes the last ACK-qualified full commit no later than the corresponding
anchor new clock. Old300 is time0 fallback only after normal budget closure;
unresolved interruption/OOM remains unknown. Earlier expired cutoffs may retain
their real ACK candidate using prior+closedjobmax to establish elapsed time;
that observed clock cannot create candidate timing. Known nonfinite failures
remain known failures. Partial work, failed attempts and lost tails cost time.

Each trajectory has common optimization allowance T_i and a single5s fixed
cleanup reserve. Cleanup cannot extend optimization or candidate qualification.
All retries share remaining allowance; max(internal,external) is charged once
per unique new job. Old300, anchors and primary jobs remain separate historical
references and are not charged again. Each operational grant requires explicit
allowed_methods within this supplement scope plus root/review/input-seal binding
and per-device caps. Prior releases authorize none of these jobs. Concurrency
uses fixed four-pair waves then two-pair tails, full_frame before ce_sum, while
logging actual concurrency and hardware. Shared-I/O and mixed historical power/
device conditions remain timing limitations, not pure algorithm throughput.

Using the already reported six primary T_i values (not reread from live files),
sumT=9163.180847903423s. Two methods therefore propose18326.361695806846s of
candidate clock plus60s cleanup =18386.361695806846s =5.107322693280h. Per-device
proposed generation caps are5827.958864988410,5786.721074224421,
3311.668353784800 and3460.013402809214s for GPU0/1/2/3. Scoring adds at most720s
(0.2h), for a proposed total5.307322693280h before root's external margin policy.
These are caps/proposals, never actual costs or authorization. The later prepare
recomputes them from the final actual tau and explicitly frozen methods.

All12 new generation outcomes must close before all72 cells uniformly seal;
only then may the unchanged score worker perform288 reads, including96 freshly
charged anchor reads. Each endpoint/canonical row retains candidate SHA and
small snapshot metadata path/SHA for SNR/Linf. Raw-string sensitivity, normalized
whole-sentence exactness, truncation and WER use the frozen original scorer.
Unknown/failure cases remain in the denominator, and no ASR result can choose a
checkpoint. Final reporting and budgets belong to root/a11.

CPU validation is restricted to a tiny tmpfs fixture for changed method scope,
288 unique slots versus the primary192, no RGE, reference-comparison metadata,
allowlist authorization and cap arithmetic. The unchanged runtime, large state
roundtrips, model identities and durability suite are not rerun while the primary
RGE jobs are live. Actual prepare and its state/audio/hash checks are deferred.
