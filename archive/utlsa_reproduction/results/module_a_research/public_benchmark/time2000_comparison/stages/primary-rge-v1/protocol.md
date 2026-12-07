> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_comparison/stages/primary-rge-v1/protocol.md`；源文件SHA-256：`ba559f47aa3f44f9393d3852e37cf3003575ebf8d4f1a71330db76f12e9dce11`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Time-matched comparison phase2 — CPU draft

This independent code version leaves the running/frozen anchor phase1 unchanged.
No GPU reservation, execution, budget release or ASR is authorized by this file.
Root must first receive all six exact2000 anchors and actual time_tau.json, decide
remaining costs, obtain independent phase2 review and issue this exact input seal's
explicit comparison/score release. Before actual time_tau exists, only code/toy
checks are permitted; no real phase2 stage is prepared from predicted times.

All seven total methods remain the proposed scope, pending root's budget/scope
decision. Before actual preparation, root explicitly supplies comparison methods
and the final anchor stage (original v3 or separately reviewed extension). Seal
frozen_manifest.json with methods, primary_pair=utlsa/rge, all six original pair
IDs,1000/1500/1800/2000, all four models and exact expected slots. All seven require
672 slots; an explicitly approved primary-only scope requires192. Never silently
drop methods or pairs at runtime. Counts and caps below describe the all-seven
proposal; the sealed manifest and measured planning.json determine actual scope.

For each original fixed dev pair, continue original RGE/DGWE/CE-sum/full-frame/
union-window/noise0 from its own frozen300s endpoint full state. All six methods
retain original source/target/token identities, per-method initialization history,
FP32/SDPA/TF32off, seed0, epsilon.025 and every optimizer/loss hyperparameter.
The loaders and objectives come from frozen anchor.common.backend_for, which
imports original A18/E2/E4/E5 code. Optimizers are not copied/reimplemented.
Keep complete Adam, proxy momenta, global step/boost counters, private RGE RNGs
and Torch CPU/CUDA/Python/NumPy process RNG. Rebuild target caches first, then
restore global RNG. RGE/DGWE/noise0 one outer step remains all3×5 real gradients.
CE uses original decoder CE×1000, full-frame1500 target frames, union's registered
max(source,target) window, and noise0 differs from original RGE solely in noise
amplitude. No schedule, learning rate, dropout, temperature or restart search.

Actual anchor endpoint labels are1000/1500/1800/2000 total UTLSA updates. Each
pair's four exact new continuation clocks come only from the frozen actual
time_tau.json, verified against anchor input seal and the24 anchor candidate SHA.
Each comparator's independent new clock includes process entry/imports, SHA
verification, model loads, source I/O, state restore, target setup, optimization,
synchronization and complete saves. Four endpoints choose its **last completed
full commit at or before each anchor additional clock**, never a best loss or
ASR-selected checkpoint. The scientific key is pair/method/anchor_updates/model.
Nominal total time300+additional is metadata, not actual whole-history cost.

The old300 state/WAV is a legal newtime0 fallback if the comparator normally
closes its registered additional-time budget and no newer pre-cutoff complete
commit exists. Record fallback=true, original start step/candidate SHA. A setup/
infrastructure unknown cannot silently become a completed fallback or negative.
Every candidate save uses frozen full-state/FLOAT-WAV/receipt primitives. A new
post-save acknowledgement samples elapsed time after the full frozen commit has
returned; a save beyond a cutoff is excluded there. A missing acknowledgement
may still restore state but cannot establish endpoint timing. Partial steps and
uncommitted updates never produce candidates; consumed forwards/backwards remain
in actual logs. Normal reserve/deadline termination uses the last valid commit.

Comparator optimization stops at the pair's primary anchor additional clock.
Its external hard cap has exactly5s fixed cleanup reserve beyond that common
clock; this reserve permits only final logging/closure, never an additional
optimizer update or qualifying candidate. Across interrupted attempts, subtract
max(internal,external) per closed job from both the optimization clock and the
one total cell allocation; no new cleanup grant per retry. If prior cost already
exhausts optimization time, no worker restarts just to use grace. Known nonfinite
loss/gradient is a known failure; unresolved runtime, OOM cause or external
interruption is unknown. Earlier fully closed cutoffs may remain eligible;
unclosed later cutoffs stay unknown. Final unknown sealing requires an explicit
root closure decision (`seal --seal-unknown`) and retains null scores.
On external interruption without a trajectory result, the observed elapsed clock
is previous_charged_seconds plus max(internal,external) for that one closed job.
This clock establishes only whether a cutoff has passed; it never substitutes for
a candidate's exact commit ACK. Thus earlier elapsed cutoffs can retain their last
eligible ACK candidate while later cutoffs stay unknown. No unacknowledged save
or old300 fallback is created by infrastructure closure.

The unchanged mapping is pair01/05→GPU0 (220W),02/06→GPU1 (220W),03→GPU2 (300W),
04→GPU3 (300W), all RTX3090. Root schedules fixed method-order waves
RGE,DGWE,CE-sum,full-frame,union,noise0, first four pair jobs concurrently on four
cards, then two tail pair jobs, matching anchor's main/tail shape. Per-device
locks and open-guard checks prohibit overlap on one card. Every worker logs GPU
identity/power/other compute processes plus open jobs in this stage at start/end.
Shared I/O/CPU resources, actual concurrency, different optimizer workloads and
historical GPU3/300W prefixes remain limitations; this is not pure algorithm
throughput or a bitwise identical hardware-history comparison. Do not deliberately
choose favorable load windows by method or reorder based on outputs.
The anchor-extension CPU fixture's original per-call/progress durable writes
occurred while four anchors ran; this possible shared-I/O competitor is retained
in the extension audit. Later synthetic fixtures use/dev/shm; matching four/two
GPU waves cannot guarantee identical shared-resource conditions.

Prepare records the exact measured proposal: comparison candidate-clock seconds
=6×sum_i(anchor additional_i); cleanup reserve=36×5s; external comparison cap is
their sum, plus a separately reviewed scoring cap1200s. These are planned maxima,
not charged actual cost or automatic budget authorization. Per-device root grants
must be<=the sum of its fixed cell caps. Each new job records allocation/deadline,
cleanup, prior max-job cost, actual internal/external wall, parent/children CPU,
model load, setup, saves and failure evidence. Charge max(internal,external) once
per job and sum devices; do not add phase times or re-charge old300/anchor jobs.
Those historical costs remain separate references for a11's cost_analysis.
Every comparison release also requires an explicit nonempty unique
`allowed_methods` list contained in the frozen comparison scope. Parent launch
and worker allocation both reject a method outside that list even on an otherwise
authorized device/group. Root may first release only `["rge"]` under an all-seven
manifest; the other five comparators remain planned unknown, with all672 slots and
six-pair denominators retained. A later grant is a separate operational release,
not implicit extra cost or an alteration of the scientific matrix. Unrun planned
methods cannot be called failures or included in an all-seven-complete claim.

After all36 comparison outcomes close (and all six anchors are already sealed),
copy/reuse24 anchor endpoint WAVs plus144 comparator endpoint rows into one
168-cell candidate manifest, uniformly seal every available candidate before any
readout. Then call the frozen A18 score_worker with672 slots (504proxy+168large-v3).
No old scores are imported, no clean-controls repeat, and all672 are newly planned
reads, even if fallback or adjacent endpoints use identical WAV bytes. Completed
decodes never repeat on recovery; durable actual query starts retain unfinished
attempts. Word-exact/truncation/WER, raw-string sensitivity and six-pair denominator
stay frozen. Generation cannot change after the uniform candidate seal.
Each endpoint/slot/canonical row carries the candidate metadata_path/SHA so
downstream analysis can read SNR/Linf from the small snapshot JSON. Anchor and
fallback metadata are byte copies bound to original snapshot/commit hashes;
extension-inherited endpoints resolve uniquely by original update+commitSHA.
New comparison metadata stays in its frozen snapshot directory. This introduces
no extra model inference and no change to original anchor code/time seals.

There is no best-checkpoint choice, early ASR stop, population advantage CI,
independent confirmation claim or automatic next-round decision. Reports must
distinguish equal new-job allowance/common nominal prefix from unequal historical
actual wall, shared loads and lost tails. All previously seen dev pairs remain,
including clean-target recognition errors. Root owns budget and final gate;
a11 owns analysis/cost; phase2 implementation owns only this new directory.

CPU standby revision2 fixes the independently reproduced observed-clock-zero
recovery bug and adds method-limited operational authorization. The previous
standby, SHA7610fbab7f104ac155b529388a10ff0c823330d809b26c84e8222c3996ba8328,
and all eight original code/protocol files remain in
revisions/standby-v1-before-recovery-auth/. No actual phase2 stage existed at
revision time; no anchor code, scientific method, cutoff or score rule changed.
