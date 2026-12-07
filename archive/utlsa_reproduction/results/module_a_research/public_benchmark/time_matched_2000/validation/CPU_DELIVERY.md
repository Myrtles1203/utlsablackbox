> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time_matched_2000/validation/CPU_DELIVERY.md`；源文件SHA-256：`6c6cc93b9b49ba6d8023393291b203857625662fe817e0e759ef2c257ed7dd61`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Phase1 anchor CPU delivery

Stable prepared stage: `stages/anchor-draft-v2`.
Input seal SHA256:
`b503df28ebb2e7caa48f3b24ee991991c8533513ceda2de4e67c2b29a549068e`.
Runner SHA256:
`8928c65634448bc2bde691d4af8a2ad2a9b742eb9403620ba58b4c6d9d1a6e61`.
Protocol SHA256:
`2640ab629a030b7b23ff0d0d51aae7427c8110722d1a9fe58c308d048443f970`.
Local guard is byte-identical to A18:
`6eabe754feb06d797ac08b1e4f5fe364ab7aea8d1715319741725d17a014d468`.

Final command, run from this directory:

```bash
$WORKSPACE/TriShardBench/.venv/bin/python -B validate.py --out validation/cpu-v2 --stage-dir stages/anchor-draft-v2
```

Four tests passed, then real CPU prepare, verify and recover passed. Exact argv,
stdout/stderr SHA and process CPU times are in `cpu-v2/01.command.json` through
`04.command.json`, with source hashes/environment in `cpu-v2/summary.json`.
Final four-command total wall20.137456s, CPU user24.498853s/system1.597303s;
GPU0. The designated environment matches frozen A18: Python3.12.12,
torch2.6.0+cu124, transformers4.51.3, torchaudio2.6.0+cu124, NumPy2.5.2,
soundfile0.13.1. No CUDA initialization, weights/model load, ASR or approved
release occurred. Root's reservation is separate from an execution release.

Real preparation verified all four original input seals and their frozen code/
model fingerprints/small-file hashes, plus42 original full-state/candidate hashes
against their unified generation seals. All42 full states are byte-copied with
old identities intact; their actual loaders restore the candidate/global step.
`import_audit.json` retains every old path/SHA, nominal300, actual old commit time,
canonical/input/candidate seal SHA. New verify/recover checks all42 imported SHA
and unchanged old seal SHA through the new input/external seal. No large model
weight hash is repeated. No old source, stage, seal, protocol, result or budget
file was modified.

The tests use the actual frozen UTLSA adapter/A15 update on CPU toy losses:

- Starting at global update17, continue through22 with exact commits and Adam
  step22; the boost's original global modulo clock and cumulative boost count
  remain. Five updates produce15 actual toy forward/backward starts, not a
  relabeled per-model step. Startup time is included.
- A synthetic interruption after a complete state/WAV commit restores that
  state and continues with prior cost+new startup included. Missing endpoint-time
  acknowledgement remains absent: a later update does not fabricate its time.
- Budget protection leaves generation unknown/incomplete; explicit nonfinite
  loss is a known numerical failure. Neither creates a completed target step.
- max(internal150,external100) charges150 once, leaves1350 of a1500 pair cap,
  respects group limits, rejects zero allowance/open same-device guard, and an
  actual unapproved release file cannot authorize execution. Synthetic approval
  exists only in an in-memory patched test read, never as an approved file.

Earlier CPU failures are retained, rather than deleted:

1. `cpu-failure-v1/` contains the original test file and failed stdout/stderr.
   The toy old identity omitted the real state's `device` field, so setup audit
   failed before updates. Correcting this fixture made the core tests pass;
   no optimization statement changed. The initial direct unittest reported
   1.235s and its retained repeat reports its own elapsed time in stderr.
2. `cpu-v1/` contains exact command/cost records and pre-fix source copies. The
   four core tests passed (wall10.139713s), but real prepare failed (wall4.604330s)
   because the new name `prepare.py` shadowed A10's existing absolute
   `from prepare import digest`. This was an entry-point implementation issue.
   The minimal fix renamed only the new file to `cpu_prepare.py`; old A10 import
   and all frozen files stayed untouched. Failed run CPU user totals19.345402s,
   system1.247311s, wall14.744043s, GPU0. `cpu-v1` is not a usable prepared stage.

Current recovery lists all six anchors as `infra_unknown/not_started`, retaining
old completed counts473/456/473/441/468/530. There are0 new jobs/calls/cost and no
`time_tau.json`. No score/known miss/2000 endpoint is imputed. This is a CPU-ready
phase1 draft, pending independent review and root freeze/release.

Only the anchor path is enabled. All-six time sealing requires exact2000 and the
four exact-time acknowledgements. If an endpoint acknowledgement is lost to an
interruption, the time seal refuses to invent it. A subsequent phase2 must be a
separate code/seal version; it must not edit these frozen phase1 files. Later
comparison budgets and672 ASR reads need root's independent authorization.
