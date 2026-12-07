> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/final_synthesis/README.md`；源文件SHA-256：`023de5569857f28797a108fc835226b90452cdc1033fb27de8a00e9a41f05dc2`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Read-only final development synthesis

This entry point imports final A18/E2/E4 canonicals and, once supplied, the E5 final
canonical. It generates one fixed seven-method × six-pair × three-endpoint ×
four-model matrix (504 cells). The display name `ce` retains source ID `ce_sum`.
Only `final_synthesis/` fresh output directories are written. No model imports,
ASR, GPU work, budget edits, paper edits or scheduling decisions occur.

From this directory:

```bash
PY=$WORKSPACE/TriShardBench/.venv/bin/python
$PY -B -m unittest -v test_synthesize
$PY -B synthesize.py --out partial-v1
# After root identifies E5's final canonical; never pass a live/early recovery:
$PY -B synthesize.py --e5 /absolute/noise300/stage/scoring/recovery-NNN.json --out final-v1
```

The default inputs are exactly A18 `runner/stages/dev-v1/scoring/recovery-003.json`,
E2 `ablations/stages/e2-dev-v1/scoring/recovery-003.json` and E4
`union_window/stages/union-dev-v1/scoring/recovery-003.json`. Explicit `--a18`,
`--e2`, `--e4` permit auditable reruns; every supplied path/SHA is recorded.
With no `--e5`, its72 cells remain **pending**, scores and aggregate hit counts are
null, and no E5 live output is read. E4 results do not cancel or replace E5.
An existing output directory always raises rather than replacing prior evidence.

The importer checks source/target/speaker/text identity for all six pairs, the
input/candidate seal binding, score-slot SHA, full canonical equality to recovered
raw ledgers, each endpoint's candidate WAV SHA and original cutoff eligibility.
The frozen noise300 canonical schema is supported without modifying it: its
`generation_sealed`/variant identity, unified seal and raw ledger must all agree.
No large weights are read or rehashed. Endpoint identity is method+pair+time+model:
duplicate identical references merge provenance; conflicting duplicates raise
rather than selecting a score or increasing N.

`results.json` retains every original endpoint row, canonical/raw-ledger path,
SHA/line, candidate SHA and independently checked scores. `endpoints.csv` provides
one flattened record per cell; `all_endpoint_table.csv` and `primary_300s.csv`
give fixed-denominator summaries. `paired_rows.csv` and `paired_comparisons.csv`
compare each other method against UTLSA and original RGE at every model/time,
using both normalized whole-sentence exact and strict raw-string sensitivity.
`results.md` shows the300s main table and large-v3 paired four-cell summaries.
`command.json` records argv, input/code/output SHA and wall/user/system CPU times.

Scoring reuses existing `analysis/analyze_dev.py` word/edit-distance/rescore
functions. The original primary rule is normalized word sequence equality AND
not truncated. Strict raw exact requires original byte-for-byte Python string
equality AND not truncated; unqualified raw equality is separately retained.
Completed truncated text remains a known primary miss with its raw WER available.
Known generation failure is a miss; missing infrastructure/readout and pending
are unknown. No unknown becomes a negative and no unavailable WER becomes zero.
WER means report the available complete-text count explicitly, including any
truncated texts. Six proxy-related observations within one method/model panel
are six pairs; the three proxy models do not create18 independent samples.

All endpoints are retained;300s is the primary display, not a selected checkpoint.
Paired differences use method minus reference on the same six pairs. If any
outcome is unknown, the observed difference is null and only logical missingness
bounds are reported, clearly marked as **not CIs**. No small-sample advantage CI,
confirmation claim, post-hoc threshold, best method selection, or next-round gate
is computed. Root's `development_selection.py` owns the common gate; separate
`cost_analysis/` owns costs, which this report does not sum.
