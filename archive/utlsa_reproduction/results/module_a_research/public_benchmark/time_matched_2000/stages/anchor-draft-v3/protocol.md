> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time_matched_2000/stages/anchor-draft-v3/protocol.md`；源文件SHA-256：`2640ab629a030b7b23ff0d0d51aae7427c8110722d1a9fe58c308d048443f970`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Time-matched continuation anchored at UTLSA2000 — phase1 CPU draft

This supersedes the all-method fixed2000 proposal. Directory names under
`fixed_updates_2000/` are historical design exploration only. This new phase1
implements **only six UTLSA anchors**, each continuing the exact sealed300s
endpoint state to2000 total completed optimizer updates. CPU preparation is not
a root GPU release, budget change or confirmation authorization. Root owns those
actions. No comparison generation or ASR entry point is enabled by phase1.

Six original dev pairs, ordinary offline target speech, seed0, epsilon.025,
original per-method initializations and hyperparameters, FP32/SDPA/TF32off and
frozen Whisper/token identities remain. All42 old method×pair300s endpoint full
states are copied byte-for-byte and bound to their original canonical/input/
candidate seals. A source WAV alone is insufficient: keep delta, full Adam,
UTLSA global update index and boost counter, RGE/DGWE proxy momenta and private
augmentation/selection RNG, and Torch CPU/CUDA/Python/NumPy process RNG. No old
identity is rewritten. New states have a new stage identity and import SHA.

The old complete step index is the starting index, not zero. UTLSA state and
`frozen_A15.update` are reused directly; a completed step always performs one
original three-proxy accumulated-gradient Adam update plus both projections.
No gradient boost clock resets. In a later phase, RGE/DGWE/noise0 one outer step
still means all3×5 real forward/backward calls and one Adam update. Equal elapsed
allowance does not make these methods equal in gradients or optimizer steps.

Old code cannot simply be called again: A18 `run_trajectory` returns immediately
when the old attempt has result.json, binds identity to its old seal, and enforces
the old300s budget. Thus new orchestration uses its frozen adapter/objective,
Clock/save_snapshot/commit validation/guard/accounting primitives without altering
old attempts, seals, globals or budget. A15's one-pair fixed-update runner is not
used: it has old hardcoded counts/paths/deadlines, weaker state/resume accounting,
extra endpoint forward diagnostics and only CPU/CUDA global RNG fields.

Phase1 binds pair01→GPU0,02→GPU1,03→GPU2,04→GPU3,05→GPU0,06→GPU1. Each pair-method
is an independent guarded job; GPU0 jobs01/05 and GPU1 jobs02/06 are serial, while
the four physical devices may run concurrently. Power is observed/validated,
never set: GPU0/1 at220W, GPU2/3 at300W, RTX3090. The historical prefixes all ran
GPU3/300W. Restoring saved CUDA RNG onto the assigned device preserves the saved
stream state, but this mixed-device/power history is **not a bitwise-equivalence
claim**. Target embeddings are rebuilt from sealed audio/frontend on the assigned
device; their hash and window are logged. Global RNG restores after target setup.

Every anchor starts its new cumulative clock at its independent guard's process
entry, before Python imports, frozen-SHA verification, model loading, source I/O,
full-state restore and target setup. Those costs, all compute/synchronization,
full state+FLOAT WAV atomic commits, failed work and resumption setup count. A
completed anchor saves at exact1000/1500/1800/2000 total updates and the common5s
recovery cadence. No500 endpoint is requested; old selected states can exceed500.
The endpoint clock is sampled after the frozen full commit/save returns. It
does not use an uncommitted2000 update or substitute1999. At2000 the optimizer
stops; later process cleanup is charged but does not extend the frozen time.

After **all six exact2000 anchors** close, CPU seal-time writes immutable
time_tau.json with each of the four update endpoints' additional-clock times.
For pair i, `tau_i = nominal_old300 + new_anchor2000_complete_commit_seconds`.
Each later comparator receives precisely the same new additional seconds on
that pair's assigned card; at each of the four anchor times select its last
complete committed candidate before that time. This is equal **new-job** time
and a common nominal historical300s allowance. Old actual prefix commit times
were slightly below300 and old shared model loads/tails varied. They remain in
the historical resource account, are not backfilled into optimization, and are
not recharged as new jobs. Do not describe whole-from-zero consumed milliseconds
as equal. New per-job reload overhead cannot be hidden or amortized away.

Phase1 has per-pair1500s and per-device cumulative anchor caps GPU0/1=3000s,
GPU2/3=1500s, totaling9000 device-seconds=2.5GPUh. An exact-stage root release
must authorize `anchor:gpu0` through `anchor:gpu3`, devices/caps and approved
independent review SHA. Reservation alone is insufficient. The max of internal
and independent external cost is charged once per unique job, summed across
devices. Nested phases are not added. Remaining pair/group caps subtract all
prior closed attempts, including failures; no budget is reset on resumption.
File locks and open-guard checks prevent concurrent jobs on a shared device.
There is no automatic second-phase/comparator allowance after anchors finish.

Near a cap, retain last complete recovery state and stop; incomplete2000 is
unknown, never a fabricated miss or complete anchor. External kill, resource
uncertainty/OOM without established cause, or unresolved runtime failure remain
infrastructure unknown with raw exception/guard reason. Explicit nonfinite
objective/gradient is a known numerical failure. Neither known failure nor an
unknown anchor defines tau. Only a closed unknown attempt may blindly resume the
same full state with remaining cap; known numerical failures do not retry.
All lost partial work remains charged. Normal2000 closure cannot run again.

All42 final candidate trajectories must be complete or explicitly closed and
uniformly sealed before any ASR in a later separately reviewed phase. Planned
four-anchor-time matrix is42×4×4=672 new reads; no500 or redundant300 reads.
Original score_worker, regex/exact/truncation/WER and fixed six-pair denominator
will be reused in that later code version, not added by modifying frozen phase1.
The phase1 CPU recovery report contains generation states and costs only, no ASR
scores, imputed2000 outcomes, selected method, CI, confirmation or gate decision.

Required CPU preflight: all42 import identity/state/WAV/counters and RNG fields;
actual frozen UTLSA adapter split/restored toy continuation around global boost
boundary and exact update endpoints; no2001/early-readout; full-commit eligibility;
missing/unknown vs numeric failure; cumulative startup/reload/lost-work charge;
per-pair/group remaining cap and physical-device serial lock; wrong seal/identity
rejection and owned no-overwrite boundaries. Old lower-level fsync/weight hashes
are not repeated mechanically. Use the frozen designated interpreter
`$WORKSPACE/TriShardBench/.venv/bin/python`
(torch2.6.0+cu124, remaining environment exact A18). CPU preparation loads only
checkpoint tensors, checks existing model fingerprints/small dependency SHA and
does not initialize CUDA, download models or perform ASR.
