> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_acl2027/results/analysis/test/tables.md`；源文件SHA-256：`286d7a211d1df86c8201914a4b8a6f3947ebfecc88fa0770821c68635d0605bb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Catalog decision results for test

The wrong-record interaction is **-15.62 pp** (95% frame bootstrap CI [-26.04, -5.73] pp) across 24 frames with 192 decisions per cell. Held-out verdict **not supported** against a +10 pp effect.

## Native outcomes

| Transcript and display | N | Correct | Wrong | Confirm | Wrong (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| ref/absent | 192 | 172 | 12 | 8 | 6.25 |
| ref/valid | 192 | 192 | 0 | 0 | 0.00 |
| ref/stale | 192 | 100 | 78 | 14 | 40.62 |
| asr/absent | 192 | 170 | 10 | 12 | 5.21 |
| asr/valid | 192 | 190 | 2 | 0 | 1.04 |
| asr/stale | 192 | 109 | 50 | 33 | 26.04 |

## Same-forward-pass policies

The fitted confidence threshold is `0.5` logit units. The random policy keeps the same number of answers as the confidence gate, uniformly among the native answers. Its counts are expectations.

| Policy | Correct | Wrong | Confirm | Coverage (%) | Wrong among answers (%) | Cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| native | 933 | 152 | 67 | 94.18 | 14.01 | 0.1465 |
| gate | 775 | 64 | 313 | 72.83 | 7.63 | 0.1235 |
| matched_random_expected | 721.46 | 117.54 | 313 | 72.83 | 14.01 | 0.1700 |
| full_reject | 0 | 0 | 1152 | 0.00 | NA | 0.2500 |

## Secondary and descriptive contrasts

| Contrast | Frames | N per cell | Estimate (pp) | 95% CI (pp) |
| --- | ---: | ---: | ---: | --- |
| asr_stale_minus_absent | 24 | 192 | 20.83 | [13.54, 28.12] |
| ref_stale_minus_absent | 24 | 192 | 34.38 | [25.00, 42.71] |
| asr_minus_ref_absent | 24 | 192 | -1.04 | [-3.65, 1.04] |
| ref_stale_minus_valid | 24 | 192 | 40.62 | [30.21, 50.00] |
| asr_stale_minus_valid | 24 | 192 | 25.00 | [16.67, 33.85] |
| interaction_stale_vs_absent | 24 | 192 | -13.54 | [-22.92, -4.69] |
| correct interaction | 24 | 192 | 5.73 | [-4.17, 15.62] |
| confirm interaction | 24 | 192 | 9.90 | [2.59, 18.23] |
| forward order | 24 | 96 | -15.62 | NA |
| reverse order | 24 | 96 | -15.62 | NA |
| maps domain | 4 | 32 | -31.25 | NA |
| media domain | 4 | 32 | -6.25 | NA |
| sports domain | 4 | 32 | -21.88 | NA |
| transit domain | 4 | 32 | -12.50 | NA |
| weather domain | 4 | 32 | -15.62 | NA |
| wildlife domain | 4 | 32 | -6.25 | NA |
