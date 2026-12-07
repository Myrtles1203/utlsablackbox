> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_analysis_draft/fixtures/README.md`；源文件SHA-256：`0db8eb5e0d3f5f3a7456cae73feaac1e0284c3fb3e9662758a03e607b6787277`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Synthetic analyzer fixtures only

These manually specified flags are fictional software-test examples. They do not describe actual waveforms, transcripts, runs, selected study IDs, or study results. No pool or random sample was generated for these examples.

`synthetic_manifest.json` has `fixture_only: true`, fictitious method versions, and a deliberately zero-filled panel digest. Its nominal `M=8, n=5` and two repeated families demonstrate the input contract and do not change the proposed `M=60, n=48`, eight-repeat study design.

`synthetic_sealed_outcomes.json` illustrates all four paired cells, a known algorithmic failure, an exact but ineligible attempt, secondary descriptive outcomes, and seed switches. `synthetic_missing_outcomes.json` replaces selected primary records with unresolved infrastructure outcomes to exercise constrained completion bounds. Both reference the exact example manifest bytes by SHA-256. Their `sealed: true` flags serve only to exercise the parser.
