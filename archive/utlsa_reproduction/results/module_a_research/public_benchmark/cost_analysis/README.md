> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/cost_analysis/README.md`；源文件SHA-256：`b3bf7becc465a6841dd9c08a3ca9c173c5c1f73133712f2131b578fddcee59f9`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Public development cost summary

Read-only, Python-standard-library reporting for closed A18/E2/E3/E4 jobs.
`summarize.py` directly reuses the reviewed `diagnostics/report.py` evidence,
unique-job time reconciliation and actual proxy-event counting functions. It
cross-checks raw clocks against each stage's existing reviewed summary, including
the original A18 diagnostics and E2/E3 results, instead of rerunning ASR or
reconstructing a model audit. No model, torch, audio, dataset selection or GPU
operation is used. Nothing outside this directory is written.

```bash
python -B test_costs.py
python -B summarize.py --out reports/v1
```

The output directory must be new and strictly inside `cost_analysis/`. It
contains `report.json`, `report.md`, `jobs.csv`, `endpoints.csv`,
`trajectories.csv` and the exact `command.json`. Every source read is SHA256
listed in the JSON, including raw job clocks, proxy/query ledgers, endpoint
manifests, summaries and the read-only root budget snapshot. Re-running requires
a fresh output name; old reports remain immutable snapshots.

E5 is omitted from the baseline report because it was not closed at task time.
After root closes its jobs and canonical recovery, pass that stage explicitly:

```bash
python -B summarize.py --out reports/v2_with_e5 --include-e5-stage ../noise300/stages/noise300-draft-v1
```

An open or empty optional stage is rejected. The command reads its original
method/variant and actual raw clocks; it never fills in planned time as measured
spend. No E5 values are inferred in `v1`.

GPU-associated seconds are the maximum of each unique job's external and
internal clocks, summed once. CPU user/system come only from the external
guard+worker resource measurement; internal CPU is retained for audit and not
added again. Root's already settled rounded hours are matched to the original
raw-job path and shown separately. This script neither rounds new charges nor
updates the root budget. These public-job totals are not the global cumulative
budget or a new reservation. CPU preparation/download/review activity outside
the GPU jobs is outside those CPU columns; report CPU work is recorded separately.

Generation, formal scoring, smoke validation and E3's mixed diagnostic job are
separate categories. Model loading, shared scoring and process overhead have
no exact per-method allocation, so the report does not invent one. The original
trajectory timing and checkpoint costs remain descriptive subphases contained
in the unique job totals. Unsaved/partial tail calls and all failed work stay
charged even when a saved endpoint has fewer updates.

Method and variant identities are copied unchanged. Each registered time
endpoint retains saved updates, SNR/L∞ and actual ledger calls through its
cutoff/selected commit. The all-trajectory totals retain later discarded calls.
E3 has its original 20-update endpoints and phase-specific forward/backward-start
counts, not fabricated 100/200/300-second candidates. Backward hooks prove a
backward started; they are not relabeled as completed backward operations.
Endpoint counts are cumulative, not independent costs to add together.

Imported E2/E4 (and later E5) score rows retain original cost ownership and
contribute zero new queries or GPU time. Physical jobs are never collected from
imported summaries. This report makes no method-selection, success-normalized
efficiency or main scientific conclusion.
