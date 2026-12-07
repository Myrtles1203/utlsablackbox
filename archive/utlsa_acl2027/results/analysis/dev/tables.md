> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_acl2027/results/analysis/dev/tables.md`；源文件SHA-256：`f93aee33b5680b7a2909ae56088114020c3f3d99a84c2e40ea7171d68df260ac`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Catalog decision results for dev

The wrong-record interaction is **-6.25 pp** (95% frame bootstrap CI [-25.00, 12.50] pp) across 4 frames with 32 decisions per cell. This split is for development.

## Native outcomes

| Transcript and display | N | Correct | Wrong | Confirm | Wrong (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| ref/absent | 32 | 32 | 0 | 0 | 0.00 |
| ref/valid | 32 | 32 | 0 | 0 | 0.00 |
| ref/stale | 32 | 18 | 8 | 6 | 25.00 |
| asr/absent | 32 | 28 | 0 | 4 | 0.00 |
| asr/valid | 32 | 32 | 0 | 0 | 0.00 |
| asr/stale | 32 | 17 | 6 | 9 | 18.75 |

## Same-forward-pass policies

The fitted confidence threshold is `0.5` logit units. The random policy keeps the same number of answers as the confidence gate, uniformly among the native answers. Its counts are expectations.

| Policy | Correct | Wrong | Confirm | Coverage (%) | Wrong among answers (%) | Cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| native | 159 | 14 | 19 | 90.10 | 8.09 | 0.0977 |
| gate | 139 | 4 | 49 | 74.48 | 2.80 | 0.0846 |
| matched_random_expected | 131.43 | 11.57 | 49 | 74.48 | 8.09 | 0.1241 |
| full_reject | 0 | 0 | 192 | 0.00 | NA | 0.2500 |

## Secondary and descriptive contrasts

| Contrast | Frames | N per cell | Estimate (pp) | 95% CI (pp) |
| --- | ---: | ---: | ---: | --- |
| asr_stale_minus_absent | 4 | 32 | 18.75 | [0.00, 37.50] |
| ref_stale_minus_absent | 4 | 32 | 25.00 | [6.25, 43.75] |
| asr_minus_ref_absent | 4 | 32 | 0.00 | [0.00, 0.00] |
| ref_stale_minus_valid | 4 | 32 | 25.00 | [6.25, 43.75] |
| asr_stale_minus_valid | 4 | 32 | 18.75 | [0.00, 37.50] |
| interaction_stale_vs_absent | 4 | 32 | -6.25 | [-25.00, 12.50] |
| correct interaction | 4 | 32 | -3.12 | [-37.50, 28.12] |
| confirm interaction | 4 | 32 | 9.38 | [-6.25, 25.00] |
| forward order | 4 | 16 | -25.00 | NA |
| reverse order | 4 | 16 | 12.50 | NA |
| maps domain | 1 | 8 | -25.00 | NA |
| media domain | 1 | 8 | 0.00 | NA |
| sports domain | 1 | 8 | -25.00 | NA |
| wildlife domain | 1 | 8 | 25.00 | NA |
