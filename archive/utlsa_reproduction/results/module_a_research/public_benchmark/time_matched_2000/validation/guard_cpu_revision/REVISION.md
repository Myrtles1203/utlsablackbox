> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time_matched_2000/validation/guard_cpu_revision/REVISION.md`；源文件SHA-256：`a26c58cc03e2b036974891dc46fa097e29dd797be3b36218d9abe4af189d2977`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# v3: include pre-guard launcher CPU

Root authorized this narrow change following a9's P2 finding. The new local
guard previously sampled parent CPU usage only inside guard.run, after launcher
imports/verification. Its wall clock already began at runner entry, so the CPU
scope omitted that startup work. No GPU job had run.

Only local `guard.py`, README example paths, and one new CPU fixture changed.
The parent is a fresh standalone process owning one job; its self user/system
usage is now the absolute process-lifetime rusage at guard closure. Worker and
descendant CPU remains the reaped-children delta from guard entry, counted once.
Internal worker CPU remains diagnostic and is not added again. external_time
explicitly records this scope. No optimizer, objective, state, update, clock,
cutoff, device assignment or release/cap logic changed.

Old local guard and README are preserved as `guard.before.py` and
`README.before.md`. The old guard SHA is the original A18 guard
`6eabe754feb06d797ac08b1e4f5fe364ab7aea8d1715319741725d17a014d468`.
New guard SHA:
`a8384a2aa7aa0bd93784ccf5319b5550d24e4f332c59d71ad7bfe2ffb70f7b05`.
The actual frozen A18 guard and all prior experiment files were not modified.

Use fresh `stages/anchor-draft-v3`, seal SHA256
`db77760b6bd1743a2e8e2f3fdc2662b86cdc71982e0b232ac1edc25114498af5`.
v2 stage, CPU records and input seal remain as historical artifacts; its old
external-source references deliberately describe the pre-revision code. It is
not the release target under the revised local guard. README examples now use v3.

Associated preflight is recorded in `validation/cpu-v3/`:

```bash
$WORKSPACE/TriShardBench/.venv/bin/python -B -m unittest -v test_guard_cpu
$WORKSPACE/TriShardBench/.venv/bin/python -B runner.py prepare --stage-dir $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time_matched_2000/stages/anchor-draft-v3
$WORKSPACE/TriShardBench/.venv/bin/python -B runner.py verify --stage-dir $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time_matched_2000/stages/anchor-draft-v3
$WORKSPACE/TriShardBench/.venv/bin/python -B runner.py recover --stage-dir $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time_matched_2000/stages/anchor-draft-v3
```

All four commands passed. The new single fixture spends at least60ms process CPU
before guard entry and mocks Popen, without executing a worker/model/GPU. It
checks self CPU covers the entire pre-guard baseline, children CPU remains its
delta, and total CPU is the one sum of these two scopes. This would reject the
old late parent baseline. Existing four algorithm/orchestration tests were not
rerun; their code and runner/objective logic are unchanged and v2 evidence applies.

Associated commands total wall9.953304s, CPU user14.764071s/system1.162466s;
GPU0. prepare again verifies original seals, model fingerprints and all42 imported
state/WAV hashes; verify/recover pass with zero new jobs/ASR. Exact command,
stdout/stderr SHA, CPU time and source SHA are in cpu-v3/summary.json and per-command
records. No new approved release or budget write was made. Independent review
and root's exact v3 release remain pending.
