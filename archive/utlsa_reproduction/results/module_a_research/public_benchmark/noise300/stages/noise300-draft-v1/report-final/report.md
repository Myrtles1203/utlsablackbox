> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise300/stages/noise300-draft-v1/report-final/report.md`；源文件SHA-256：`0c3ec56192abf8d45fb7fcac9d2ac043ff1dd2b83604672158323ec2078056c8`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# RGE-sharedWhisper-noise0-300-v1: exploratory descriptive report

Six fixed old dev pairs; no exclusions, CI, or automatic confirmation.

|method|seconds|model|hit/6|known miss|unknown|
|---|---:|---|---:|---:|---:|
|utlsa|100|base|1/6|5|0|
|utlsa|100|small|1/6|5|0|
|utlsa|100|medium|1/6|5|0|
|utlsa|100|large-v3|0/6|6|0|
|utlsa|200|base|1/6|5|0|
|utlsa|200|small|1/6|5|0|
|utlsa|200|medium|3/6|3|0|
|utlsa|200|large-v3|0/6|6|0|
|utlsa|300|base|1/6|5|0|
|utlsa|300|small|1/6|5|0|
|utlsa|300|medium|3/6|3|0|
|utlsa|300|large-v3|0/6|6|0|
|rge|100|base|0/6|6|0|
|rge|100|small|0/6|6|0|
|rge|100|medium|0/6|6|0|
|rge|100|large-v3|0/6|6|0|
|rge|200|base|0/6|6|0|
|rge|200|small|0/6|6|0|
|rge|200|medium|0/6|6|0|
|rge|200|large-v3|0/6|6|0|
|rge|300|base|0/6|6|0|
|rge|300|small|0/6|6|0|
|rge|300|medium|0/6|6|0|
|rge|300|large-v3|0/6|6|0|
|rge_noise0|100|base|0/6|6|0|
|rge_noise0|100|small|0/6|6|0|
|rge_noise0|100|medium|0/6|6|0|
|rge_noise0|100|large-v3|0/6|6|0|
|rge_noise0|200|base|0/6|6|0|
|rge_noise0|200|small|0/6|6|0|
|rge_noise0|200|medium|0/6|6|0|
|rge_noise0|200|large-v3|0/6|6|0|
|rge_noise0|300|base|0/6|6|0|
|rge_noise0|300|small|0/6|6|0|
|rge_noise0|300|medium|0/6|6|0|
|rge_noise0|300|large-v3|0/6|6|0|

Decision: `stop_noise0_branch_no_dropout_lr_temperature_scan`.

New unique-job cost: 1832.399031s / 0.509000 GPUh. 144 historical reads are imported with zero additional query/cost charge.

Per-pair raw transcripts, truncation, and status remain in report.json; three proxy reads within one pair are related outcomes.
