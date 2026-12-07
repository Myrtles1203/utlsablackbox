> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement_analysis/reports/supplement-final-v1/report.md`；源文件SHA-256：`f00a6e74c6c2f2ec41a0af91ffaae3bdb6ff34bb652c8f544c9775fc6d6ce89c`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Exploratory time-calibrated supplement

Six known development pairs,288 new readout slots; original UTLSA/full-frame/CE. There is no primary pair, population CI or+10pp gate. Original RGE primary remains a separate historical reference.

|method|model|anchor updates|exact/6|known miss|unknown|
|---|---|---:|---:|---:|---:|
|utlsa|base|1000|1/6|5|0|
|full_frame|base|1000|0/6|6|0|
|ce_sum|base|1000|6/6|0|0|
|utlsa|small|1000|1/6|5|0|
|full_frame|small|1000|2/6|4|0|
|ce_sum|small|1000|6/6|0|0|
|utlsa|medium|1000|3/6|3|0|
|full_frame|medium|1000|3/6|3|0|
|ce_sum|medium|1000|4/6|2|0|
|utlsa|large-v3|1000|0/6|6|0|
|full_frame|large-v3|1000|0/6|6|0|
|ce_sum|large-v3|1000|0/6|6|0|
|utlsa|base|1500|1/6|5|0|
|full_frame|base|1500|1/6|5|0|
|ce_sum|base|1500|4/6|2|0|
|utlsa|small|1500|1/6|5|0|
|full_frame|small|1500|2/6|4|0|
|ce_sum|small|1500|4/6|2|0|
|utlsa|medium|1500|3/6|3|0|
|full_frame|medium|1500|3/6|3|0|
|ce_sum|medium|1500|4/6|2|0|
|utlsa|large-v3|1500|1/6|5|0|
|full_frame|large-v3|1500|0/6|6|0|
|ce_sum|large-v3|1500|0/6|6|0|
|utlsa|base|1800|1/6|5|0|
|full_frame|base|1800|1/6|5|0|
|ce_sum|base|1800|6/6|0|0|
|utlsa|small|1800|0/6|6|0|
|full_frame|small|1800|2/6|4|0|
|ce_sum|small|1800|6/6|0|0|
|utlsa|medium|1800|3/6|3|0|
|full_frame|medium|1800|3/6|3|0|
|ce_sum|medium|1800|5/6|1|0|
|utlsa|large-v3|1800|0/6|6|0|
|full_frame|large-v3|1800|0/6|6|0|
|ce_sum|large-v3|1800|0/6|6|0|
|utlsa|base|2000|1/6|5|0|
|full_frame|base|2000|1/6|5|0|
|ce_sum|base|2000|5/6|1|0|
|utlsa|small|2000|0/6|6|0|
|full_frame|small|2000|1/6|5|0|
|ce_sum|small|2000|4/6|2|0|
|utlsa|medium|2000|3/6|3|0|
|full_frame|medium|2000|3/6|3|0|
|ce_sum|medium|2000|4/6|2|0|
|utlsa|large-v3|2000|0/6|6|0|
|full_frame|large-v3|2000|1/6|5|0|
|ce_sum|large-v3|2000|0/6|6|0|

Exploratory2000-anchor reference contrasts (logical missing-outcome bounds, not CIs):

```json
[
  {
    "left_method": "utlsa",
    "right_method": "full_frame",
    "model": "large-v3",
    "anchor_updates": 2000,
    "metric": "hit",
    "denominator": 6,
    "both_hit": 0,
    "left_only": 0,
    "right_only": 1,
    "neither_hit": 5,
    "unknown_pairs": 0,
    "logical_difference_lower": -0.16666666666666666,
    "logical_difference_upper": -0.16666666666666666,
    "observed_difference": -0.16666666666666666,
    "interval_type": "logical_missing_outcome_bounds_not_confidence_interval"
  },
  {
    "left_method": "utlsa",
    "right_method": "ce_sum",
    "model": "large-v3",
    "anchor_updates": 2000,
    "metric": "hit",
    "denominator": 6,
    "both_hit": 0,
    "left_only": 0,
    "right_only": 0,
    "neither_hit": 6,
    "unknown_pairs": 0,
    "logical_difference_lower": 0.0,
    "logical_difference_upper": 0.0,
    "observed_difference": 0.0,
    "interval_type": "logical_missing_outcome_bounds_not_confidence_interval"
  }
]
```

UTLSA planned repeated-readout positions:96; actual durable query starts:96 (0 unattempted positions; 0 retry starts); changed text:0; changed hits:0. Actual attempts include failed attempts and retries; these positions add zero independent pairs.

Actual unique physical-job max(external,internal) once, including shared fsync/concurrency, loads, failures, unsaved tail and cleanup; no pure GPU throughput claim. Prior history is a linked measured union, not a reconstructed global settled ledger. Optional root snapshot and outer controller evidence remain separate.
