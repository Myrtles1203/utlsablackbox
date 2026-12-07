> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/diagnostics/README.md`；源文件SHA-256：`cd6cf69e7cfe17ad1d8d971761cf2550945f64a85ad173a4b93900c751df455e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Read-only public dev diagnostics

`report.py` reads the stage plus the **final formal canonical recovery JSON**
and writes descriptive JSON and compact Markdown beneath a fresh directory here.
It uses only the Python standard library and never imports an ASR backend,
torch, optimization code or runner code. It writes no input or experiment file.

```bash
python -B report.py \
  --stage ../runner/stages/dev-v1 \
  --canonical ../runner/stages/dev-v1/scoring/recovery-NNN.json \
  --out ./formal-v1
```

Use the explicit final canonical supplied by root. The report requires all
264 planned score rows and all 54 generation endpoints, retaining failed and
infrastructure-unknown rows. It reads the **already selected** sealed endpoint
candidate; it never searches for a favorable checkpoint. Every selected commit's
step, acknowledgment time, L∞, SNR and raw candidate SHA are tied back to its
original snapshot and receipt. It reports both actual logged operation starts
through each cutoff and through the selected commit. Those are cumulative
snapshots and cannot be added across repeated endpoints.

Per-proxy call counts come from the actual `model_calls.jsonl` rows, including
target precomputation, partial updates, interrupted work and repeated work after
blind recovery. The runner logs objective backward **starts**, so the report
does not invent a completed-backward count or infer counts from steps times five.
Source/target audio durations, word counts and predicted target token counts
including EOS remain available alongside all ordinary clean source/target reads.
Target-recording recognizability is displayed separately, with every pair retained.

For the proxy/victim four cells, the primary descriptive proxy aggregate means
all three proxies exactly match the full target. JSON also gives any-one-proxy
and each individual proxy view. Each table has six pairs, retaining unknowns;
three proxy observations of one pair do not become three independent requests.
This entry point supplies no confidence interval, next-stage rule or scientific
verdict.

Costs are read only from unique physical `jobs/*/job.json` plus its own
`internal_cost.json` and `external_time.json`: each job contributes
`max(internal_seconds, external_seconds)` once, and only external CPU usage
(guard plus worker) contributes CPU user/system once. Nested loading, trajectory,
saving, scoring summaries and earlier canonical recovery costs are not added.
Open clocks and unknown measurements remain explicit. When clocks are closed,
the unique-job wall total must match the supplied canonical cost snapshot.

Completed-save overhead comes from each attempt's `result.json` total including
timing acknowledgment. Per-commit receipts carry a narrower measure excluding
that acknowledgment; both scopes are labeled. Unsaved progress rows repeat the
last save duration and are never summed as new saves. All saving remains a
component of the job wall charge, not an extra charge on top.

`validate_cpu.py` checks the existing registered six-pair layout, actual one-pair
smoke structure/call logs (never treated as formal results), a hand-calculated
cost fixture, and six-pair four-cell handling with unknowns. It does not run
models or create formal candidates. Run it once with `python -B validate_cpu.py`;
the result is recorded in `cpu_validation.json`.
