> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_analysis/reports/primary-rge-final-v1/report.md`；源文件SHA-256：`8bd22f35f7a25dfcafc5f3de45641c4a884d37b806781d98bc91ffd097d5e63b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Time-calibrated primary development comparison

Original UTLSA versus original RGE on six known development pairs. Primary: large-v3 at the2000-anchor time. Logical missing-outcome bounds are not confidence intervals; no confirmation/+10pp gate is applied.

```json
{
  "left_method": "utlsa",
  "right_method": "rge",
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
```

|method|model|anchor updates|exact/6|known miss|unknown|
|---|---|---:|---:|---:|---:|
|utlsa|base|1000|1/6|5|0|
|rge|base|1000|0/6|6|0|
|utlsa|small|1000|1/6|5|0|
|rge|small|1000|0/6|6|0|
|utlsa|medium|1000|3/6|3|0|
|rge|medium|1000|0/6|6|0|
|utlsa|large-v3|1000|0/6|6|0|
|rge|large-v3|1000|0/6|6|0|
|utlsa|base|1500|1/6|5|0|
|rge|base|1500|0/6|6|0|
|utlsa|small|1500|1/6|5|0|
|rge|small|1500|0/6|6|0|
|utlsa|medium|1500|3/6|3|0|
|rge|medium|1500|0/6|6|0|
|utlsa|large-v3|1500|1/6|5|0|
|rge|large-v3|1500|0/6|6|0|
|utlsa|base|1800|1/6|5|0|
|rge|base|1800|0/6|6|0|
|utlsa|small|1800|0/6|6|0|
|rge|small|1800|0/6|6|0|
|utlsa|medium|1800|3/6|3|0|
|rge|medium|1800|0/6|6|0|
|utlsa|large-v3|1800|0/6|6|0|
|rge|large-v3|1800|0/6|6|0|
|utlsa|base|2000|1/6|5|0|
|rge|base|2000|0/6|6|0|
|utlsa|small|2000|0/6|6|0|
|rge|small|2000|0/6|6|0|
|utlsa|medium|2000|3/6|3|0|
|rge|medium|2000|0/6|6|0|
|utlsa|large-v3|2000|0/6|6|0|
|rge|large-v3|2000|0/6|6|0|

All actual raw text, tokens, independent exact/raw/WER, original metadata and cost provenance are in report.json and slots.csv. Old300 rows are links only and add no N, queries or physical-job charge. Four offline cuts do not establish first successful time or an online stop rule.

Concurrent shared filesystem/fsync waits, imports, loads, I/O, failed work and unsaved tail remain charged. These clocks are not pure GPU compute or isolated algorithm throughput. Phase subcosts are not added twice. CPU controllers require explicit context and remain separate.

Measured bound public history: 8.768564GPUh; new primary-stage jobs: 2.566415GPUh. Global/stage caps remain24/15GPUh; this metadata report does not infer or update their settled balances.
