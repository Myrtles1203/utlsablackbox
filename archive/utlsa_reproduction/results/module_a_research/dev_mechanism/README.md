> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism/README.md`；源文件SHA-256：`fa099cbc11a739d923421fc83923eccf7b9f93e1bad7fba43038b9cf9ee62d10`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Two-pair development mechanism experiment

The actual experiment is complete in [v2](v2/README.md): 12 final candidates,
all sealed before 64 fixed scoring queries. Total conservative cost is
3639.660189117 seconds = **1.0110167192 GPU hours**, including the preserved
version-1 smoke, all four generation workers, model loading and final scoring.
No file outside `dev_mechanism/` was changed by this implementation task.

Version 1 contains the successful two-update three-arm GPU smoke and original
code/input seal. Before formal generation, independent review found missing
failure-denominator and cost-reconciliation edge handling. Version 2 fixes only
those output/orchestration paths; source hashes verify all 12 math-critical
functions/classes are identical to the passed version-1 smoke. Both versions
and all costs remain preserved. There was one smoke attempt and one formal
attempt; no failed formal cell or generation retry was omitted.

The held-out large-v3 exact word-sequence counts are masked encoder **1/4**,
full-frame encoder **0/4**, decoder CE control **0/4**. These four cells per arm
are two previously seen development pairs × two seeds, not four independent
pairs or a confirmation sample. The result supports a descriptive comparison
of proxy attainment and held-out mismatch; it does not establish superiority.
