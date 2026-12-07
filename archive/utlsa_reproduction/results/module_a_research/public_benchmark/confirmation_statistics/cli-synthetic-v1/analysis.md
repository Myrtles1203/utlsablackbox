> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/confirmation_statistics/cli-synthetic-v1/analysis.md`；源文件SHA-256：`ff64b18b658d4131f0274458f388583155a121109ea0fc58dc283a0fb9a1c783`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Confirmation statistics — DRAFT, NOT FROZEN

CPU preparation only. No confirmation authorization; local sparse rules await review.

N=60 source–target pairs; 40 speaker clusters; 12 fixed targets × 5.
UTLSA: synthetic-UTLSA; RGE: synthetic-RGE.

Equal-target difference: 0.4666666666666667; all-N unknown bounds: [0.46666666666666656, 0.46666666666666656].
95% CR2/Satterthwaite interval: [0.31460408609770074, 0.6187292472356325]; draft decision: **support**.

| Both hit | UTLSA only | RGE only | Both miss | Unknown pair |
|---:|---:|---:|---:|---:|
| 8 | 32 | 4 | 16 | 0 |

| Method | Hit | Known miss | Unknown | Known run failure (within miss) |
|---|---:|---:|---:|---:|
| utlsa | 40 | 20 | 0 | 0 |
| rge | 12 | 48 | 0 | 0 |

Admissibility diagnostics: `{"all_60_outcomes_known": true, "discordant_speakers": 30, "nonzero_score_speakers": 40, "nonconstant_pair_differences": true, "positive_finite_variance": true, "satterthwaite_df": 30.769230769230777}`.
Rejection reasons: none under the draft proposal.
Audit-only raw variance=0.00555555555556; df=30.7692307692; SE=0.07453559925.

| Fixed target | UTLSA hits | RGE hits | Unknown pairs | Difference / bounds |
|---|---:|---:|---:|---|
| target-00 | 0 | 1 | 0 | -0.2 / [-0.2, -0.2] |
| target-01 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |
| target-02 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |
| target-03 | 0 | 1 | 0 | -0.2 / [-0.2, -0.2] |
| target-04 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |
| target-05 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |
| target-06 | 0 | 1 | 0 | -0.2 / [-0.2, -0.2] |
| target-07 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |
| target-08 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |
| target-09 | 0 | 1 | 0 | -0.2 / [-0.2, -0.2] |
| target-10 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |
| target-11 | 5 | 1 | 0 | 0.8 / [0.8, 0.8] |

Per-target and leave-one-target-out results are sensitivity descriptions only; full details and raw texts are in JSON. They never select or replace the primary comparison.
