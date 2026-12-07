> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/final_synthesis/validation/CPU.md`；源文件SHA-256：`0256b42e318429ae57f65bfa93484074f11ffd7a0a345f5fa532387b3daca3c3`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# CPU validation and partial-v1 delivery

Executed from `final_synthesis/` using the designated A18 interpreter:

```bash
$WORKSPACE/TriShardBench/.venv/bin/python -B -m unittest -v test_synthesize
$WORKSPACE/TriShardBench/.venv/bin/python -B synthesize.py --out partial-v1
```

Three focused tests passed (unittest reported0.001s): raw-string sensitivity,
truncation with raw WER, known-failure versus unknown/pending, cutoff eligibility,
exact duplicate references versus conflicts, null pending aggregates, and a
hand-specified six-pair four-cell/missingness-bound calculation. No test writes
outside this directory; no model or optimization modules are imported.

The real read-only synthesis passed. `partial-v1/command.json` records canonical,
code and output SHA plus measured1.179246s analysis wall,1.126564s CPU user and
0.051485s CPU system time; GPU0. All three canonicals matched recovery from their
sealed slots/raw ledgers. Every imported row has one exact raw-ledger line and
candidate WAV SHA verified against the unified seal. No model weights were read
or hashed, no ASR ran and no prior stage or source file was changed.

Real-output shape checks:

|artifact|rows|
|---|---:|
|endpoints.csv|504|
|all_endpoint_table.csv|84|
|primary_300s.csv|28|
|paired_comparisons.csv|288|
|paired_rows.csv|1728|

Each of six completed methods contributes72 complete rows. E5 contributes72
pending placeholders with primary/raw hit and WER null, no candidate/provenance,
and aggregate hits/misses null. Its live output was not read. Expected pairs,
targets and per-method/time/model denominators remain fixed. E5 completion later
produces a new `final-v1`; `partial-v1` must stay intact.

Input canonical SHA256:

- A18: `1be55dff1bc6c57d5818a719439986c692a13fc208a13a7d1f3fbc1e745aa88f`
- E2: `ca36695e88ccce0793032827e33ad3fff8840b6afc5a0b38ad6b755e05c60b0d`
- E4: `58b7d0a7126cb16eb72b869d6080d3688704431809b1c6a03182be2b8ea37aab`

Integrator SHA256:
`e259f94fd2a71df50541c03d4e69323ff4844467865d7dbf140b9fc6032ca7c7`.
`partial-v1/results.json` SHA256:
`3cf430282bdae5bea15e0fbbe07a1e6649c126d2fe27ce532213f78aa70d368d`.
Markdown SHA256:
`3247848b24e0b06966fe6576f6b1961af67bccc4683cb38d3cee50eb96c628c1`.

This is descriptive reporting of previously viewed dev results. It computes no
advantage CI, common gate, new experiment decision or cost total. Root retains
development_selection.py; cost_analysis retains cost ownership. No failure
occurred during these CPU checks.
