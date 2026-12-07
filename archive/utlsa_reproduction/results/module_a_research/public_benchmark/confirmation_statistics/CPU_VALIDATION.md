> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/confirmation_statistics/CPU_VALIDATION.md`；源文件SHA-256：`45c7e61ccadb2edb7269abc7e0268c4641421692b1b9a9d9f6982eb379373c43`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# CPU validation — draft, synthetic only

Author reference: clubSandwich v0.7.0, commit `bc925c2c8f27cfb52ab82eab253f7f4b5253f57a`; unmodified R functions, isolated R3.6.3 and sandwich2.5-1. No complete package installation is claimed.

**PASS: 10 checks.** The latest complete evidence is `validation-v3/`; `cli-synthetic-v2/` exercises the JSON/Markdown command-line entry. Earlier validation-v1/v2 and cli-synthetic-v1 are preparation history, not additional samples.

| Same-X/cluster/contrast fixture | N / clusters | df | max covariance abs error | max contrast statistic abs error |
|---|---:|---:|---:|---:|
| balanced_60_40_normal | 60 / 40 | 30.7692307692 | 4.16e-16 | 2.13e-14 |
| balanced_60_40_binary_difference | 60 / 40 | 30.7692307692 | 5.55e-17 | 2.13e-14 |
| unbalanced_cell_means_32_21 | 32 / 21 | 9.56355279447 | 6.66e-16 | 6.22e-12 |
| general_full_rank_X_37_9 | 37 / 9 | 5.07312736663 | 9.02e-17 | 8.88e-16 |
| singleton_7 | 7 / 7 | 6 | 2.78e-16 | 3.11e-15 |

Contrast statistics include estimate, SE, contrast Satterthwaite df and both t interval limits. Covariance matrices and model matrices are also compared, not just a rounded final estimate.

The registered-structure synthetic panel has df30.7692307692, illustrating why df39 is incorrect. Independent singleton closed-form, working-model trace, row/parameterization invariance and nonbalanced target equal weighting also pass.

20,000 identity-Gaussian simulations: coverage .9502 (MCSE .00154), mean CR2 variance .01668785 vs exact .01666667. This probes the working-model approximation, not uniform finite-binary coverage.

10,000 clustered moderate-discordance binary simulations: raw coverage .9515; draft gate issuance .9999. In a different 10,000-rep sparse binary model with true difference .02, raw coverage .7015 and zero-variance fraction .2982; the proposed gate issues no main intervals. The sparse case is direct evidence against claiming that CR2 or these proposed gates guarantee binary coverage.

Known-failure handling, whole-sentence regex, exhaustive unknown assignments retaining N60, constant/within-target-constant/sparse failures and strict equality at .10 were checked. CI stays null for rejected cases while raw variance/df and reasons remain auditable.

All 12 original author files matched both Git-tree blob SHA1 and SHA256; all 7 runtime archives matched the local apt index SHA256. See `reference/provenance.json`.

Latest validation cost: {"wall_seconds": 3.0399408619996393, "python_user_seconds": 0.231232, "python_system_seconds": 0.02792299999999999, "reference_R_children_user_seconds": 2.506315, "reference_R_children_system_seconds": 0.26849799999999996, "gpu_seconds": 0}. Command-line analysis cost is separately recorded in its JSON. These are measured executions, not a claim about total development/download time. GPU=0; no real test data or ASR scoring.

Source file hashes and full environment are in `cpu_validation.json`. Statistical gates remain local proposals requiring root/reviewer freeze before any confirmation scoring.

Post-review protocol clarification: `revision/budget_status_20261128/` preserves the old protocol and records the revised status boundary. Normal registered budget completion with a qualified sealed candidate and complete readout remains `ok`; exhaustion without a qualified endpoint is known failure; incomplete readout remains unknown. The math/analyzer code and prior R/simulation evidence are unchanged. Five focused CPU cases passed; full R/simulation checks were not rerun. See the revision evidence for current protocol SHA and coverage limits.
