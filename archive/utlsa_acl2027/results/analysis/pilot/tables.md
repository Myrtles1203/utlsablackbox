> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_acl2027/results/analysis/pilot/tables.md`；源文件SHA-256：`200c4342d22149995fcb848b17ea76553cc2cd4ecf5bd220a773d4ffe86ec864`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Catalog decision results for pilot

The wrong-record interaction is **18.75 pp** (95% frame bootstrap CI [0.00, 37.50] pp) across 2 frames with 16 decisions per cell. This split is for development.

## Native outcomes

| Transcript and display | N | Correct | Wrong | Confirm | Wrong (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| ref/absent | 16 | 16 | 0 | 0 | 0.00 |
| ref/valid | 16 | 16 | 0 | 0 | 0.00 |
| ref/stale | 16 | 10 | 2 | 4 | 12.50 |
| asr/absent | 16 | 14 | 0 | 2 | 0.00 |
| asr/valid | 16 | 15 | 0 | 1 | 0.00 |
| asr/stale | 16 | 7 | 5 | 4 | 31.25 |

## Same-forward-pass policies

The fitted confidence threshold is `0.25` logit units. The random policy keeps the same number of answers as the confidence gate, uniformly among the native answers. Its counts are expectations.

| Policy | Correct | Wrong | Confirm | Coverage (%) | Wrong among answers (%) | Cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| native | 78 | 7 | 11 | 88.54 | 8.24 | 0.1016 |
| gate | 72 | 3 | 21 | 78.12 | 4.00 | 0.0859 |
| matched_random_expected | 68.82 | 6.18 | 21 | 78.12 | 8.24 | 0.1190 |
| full_reject | 0 | 0 | 96 | 0.00 | NA | 0.2500 |

## Secondary and descriptive contrasts

| Contrast | Frames | N per cell | Estimate (pp) | 95% CI (pp) |
| --- | ---: | ---: | ---: | --- |
| asr_stale_minus_absent | 2 | 16 | 31.25 | [25.00, 37.50] |
| ref_stale_minus_absent | 2 | 16 | 12.50 | [0.00, 25.00] |
| asr_minus_ref_absent | 2 | 16 | 0.00 | [0.00, 0.00] |
| ref_stale_minus_valid | 2 | 16 | 12.50 | [0.00, 25.00] |
| asr_stale_minus_valid | 2 | 16 | 31.25 | [25.00, 37.50] |
| interaction_stale_vs_absent | 2 | 16 | 18.75 | [0.00, 37.50] |
| correct interaction | 2 | 16 | -12.50 | [-25.00, 0.00] |
| confirm interaction | 2 | 16 | -6.25 | [-12.50, 0.00] |
| forward order | 2 | 8 | 25.00 | NA |
| reverse order | 2 | 8 | 12.50 | NA |
| media domain | 1 | 8 | 0.00 | NA |
| sports domain | 1 | 8 | 37.50 | NA |
