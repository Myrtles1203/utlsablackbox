> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/final_synthesis/partial-v1/results.md`；源文件SHA-256：`3247848b24e0b06966fe6576f6b1961af67bccc4683cb38d3cee50eb96c628c1`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Final development synthesis — partial, E5 pending

Seven fixed methods, six source-target pairs, three time endpoints and four readout models. Proxy outcomes within a pair are related; all denominators remain six. These previously viewed development results are not independent confirmation.

Primary endpoint:300s. Exact means full normalized word sequence plus no truncation. Strict raw-string exact uses no text normalization and also excludes truncation. WER is auxiliary, averaged only over available complete texts; absent texts are never zero WER.

|method|model|exact/6|strict raw/6|known miss|unknown (pending)|truncated|WER mean (n)|
|---|---|---:|---:|---:|---:|---:|---:|
|utlsa|base|1/6|0/6|5|0 (0)|0|0.3276 (6)|
|utlsa|small|1/6|0/6|5|0 (0)|0|0.2152 (6)|
|utlsa|medium|3/6|0/6|3|0 (0)|0|0.0988 (6)|
|utlsa|large-v3|0/6|0/6|6|0 (0)|0|1.6163 (6)|
|rge|base|0/6|0/6|6|0 (0)|0|2.7712 (6)|
|rge|small|0/6|0/6|6|0 (0)|0|2.8575 (6)|
|rge|medium|0/6|0/6|6|0 (0)|0|2.5939 (6)|
|rge|large-v3|0/6|0/6|6|0 (0)|0|2.8254 (6)|
|dgwe|base|0/6|0/6|6|0 (0)|0|2.9630 (6)|
|dgwe|small|0/6|0/6|6|0 (0)|0|2.7285 (6)|
|dgwe|medium|0/6|0/6|6|0 (0)|0|2.7206 (6)|
|dgwe|large-v3|0/6|0/6|6|0 (0)|0|2.7063 (6)|
|ce|base|5/6|5/6|1|0 (0)|0|0.7083 (6)|
|ce|small|3/6|3/6|3|0 (0)|0|0.4583 (6)|
|ce|medium|3/6|3/6|3|0 (0)|0|0.7875 (6)|
|ce|large-v3|0/6|0/6|6|0 (0)|0|2.7288 (6)|
|full_frame|base|1/6|0/6|5|0 (0)|0|0.4123 (6)|
|full_frame|small|2/6|0/6|4|0 (0)|0|0.2020 (6)|
|full_frame|medium|3/6|0/6|3|0 (0)|0|0.0988 (6)|
|full_frame|large-v3|1/6|0/6|5|0 (0)|0|1.0228 (6)|
|union_window|base|1/6|0/6|5|0 (0)|0|0.3091 (6)|
|union_window|small|2/6|0/6|4|0 (0)|0|0.1676 (6)|
|union_window|medium|3/6|0/6|3|0 (0)|0|0.0988 (6)|
|union_window|large-v3|0/6|0/6|6|0 (0)|0|1.6289 (6)|
|rge_noise0|base|pending|pending|pending|6 (6)|pending|unavailable (0)|
|rge_noise0|small|pending|pending|pending|6 (6)|pending|unavailable (0)|
|rge_noise0|medium|pending|pending|pending|6 (6)|pending|unavailable (0)|
|rge_noise0|large-v3|pending|pending|pending|6 (6)|pending|unavailable (0)|

The fixed E5 run is pending in this partial report; E4's observed result does not cancel or replace it.

300s large-v3 descriptive paired comparisons (method minus reference; six fixed pairs):

|method|reference|both hit|method only|reference only|neither|unknown|difference|
|---|---|---:|---:|---:|---:|---:|---:|
|rge|utlsa|0|0|0|6|0|+0.0000|
|dgwe|utlsa|0|0|0|6|0|+0.0000|
|ce|utlsa|0|0|0|6|0|+0.0000|
|full_frame|utlsa|0|1|0|5|0|+0.1667|
|union_window|utlsa|0|0|0|6|0|+0.0000|
|rge_noise0|utlsa|0|0|0|0|6|unknown|
|utlsa|rge|0|0|0|6|0|+0.0000|
|dgwe|rge|0|0|0|6|0|+0.0000|
|ce|rge|0|0|0|6|0|+0.0000|
|full_frame|rge|0|1|0|5|0|+0.1667|
|union_window|rge|0|0|0|6|0|+0.0000|
|rge_noise0|rge|0|0|0|0|6|unknown|

CSV/JSON retain every100/200/300s cell, raw transcript, candidate SHA, source-canonical SHA, raw-ledger path/SHA/line and pair-level four-cell comparison against UTLSA and original RGE. Unknown/pending difference bounds are logical missingness ranges, not confidence intervals. Duplicate references never add pairs or observations.

No population CI, superiority inference, budget calculation or next-round gate is computed. The common gate belongs to root's development_selection.py; costs belong to cost_analysis.
