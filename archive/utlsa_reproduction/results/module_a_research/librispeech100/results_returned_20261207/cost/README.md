> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/cost/README.md`；源文件SHA-256：`42691fabf464dc4f941d03fcb7f204591ebef0ad0856ccd8760f14b0406fbf0e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 100例五方法：导出费用与公平性独立复算

状态：PASS_EXPORTED_STATISTICS_CONSISTENCY。仅CPU读取统计与原始干净源录音，无GPU/ASR调用。

572个唯一job、500个唯一正式pair–method格；总开销 **218.194345835 GPU·h**，加历史28.51为246.704345835。新230额度内余11.805654165。这些是导出的GPU关联进程时间，不是CUDA kernel或独占设备时间。

| 方法 | 正式生成GPU·h | large-v3已知中/未知 | 候选更新均值[范围] | SNR均值dB | SNR<0条数 | 每个最终命中分摊生成GPU·h |
|---|---:|---:|---:|---:|---:|---:|
| utlsa | 41.571455 | 63/0 | 4125.43 [3710,4267] | 3.180 | 15 | 0.6599 |
| rge | 41.567362 | 1/1 | 636.15 [568,654] | 0.898 | 29 | 20.7837–41.5674 |
| dgwe | 41.569521 | 1/0 | 635.30 [577,654] | 0.727 | 31 | 41.5695 |
| ce_sum | 41.572568 | 2/0 | 3199.52 [2879,3323] | 4.196 | 11 | 20.7863 |
| full_frame | 41.571335 | 38/0 | 4123.31 [3719,4264] | 3.449 | 12 | 1.0940 |

五方法生成成本最大差异为最小值的 0.01252%；同pair五法按登记cuda路由且顺序轮换，正式每job均不超过1500秒、ACK在已用额度以内，selected步数不超过退出内存步数。8卡本实验正式job无同卡时间重叠；这不排除外部共享负载。

校准60生成job、11评分job，正式500生成job、1评分job；572条guard_killed均False。正式评分在最后生成job结束后启动，但缺少候选seal原件，不能凭时间戳验证封存全过程。

两档旧六对校准的选择均符合已登记规则：UTLSA/RGE/DGWE/CE平局保留incumbent，全帧4/6对2/6选择0.0015。仅校准汇总不能证明正式实际LR；须取回config.selected.json、selection.json及封存文件。

源录音100项SHA独立通过；以源RMS及导出扰动RMS重算的500个SNR最大误差1.60886114e-06dB，通过1e-4dB容差。生成波形未上传，L∞/RMS/SNR仍只能做内部一致性核对，不能冒充波形复核。

更高单位预算成功率：本面板等约41.57GPU·h下UTLSA命中最多，支持描述性预算效率更高；**不能说已经证明更快达到成功**，端点汇总没有首次命中或成本–成功曲线。UTLSA相对full的平均SNR低约0.27dB、相对CE低约1.02dB，因此不支持相对所有对照SNR更高；相对RGE/DGWE则更高，但仍含负SNR样本。感知音质需另作听音评测。

## 核验边界

- Charged seconds are exported summaries. Original internal_cost.json/external_cost.json are absent; max(internal,external) cannot be independently audited.
- Candidate WAVs, snapshot metadata, input/candidate seals and new-server hardware logs are absent. Reported Linf/RMS cannot be independently recomputed; only consistency is checked.
- CSV job timestamps show ordering and equal declared routing, not physical GPU UUID/power, absence of foreign workload, CUDA kernel time or target-query isolation.
- Scoring jobs combine four ASR models; per-model loading/decode time or per-query cost cannot be recovered from the pooled job CSV.
- Calibration CSV selections match the registered max-hits/tie-incumbent rule, but original six-pair readouts, selection.json and formal selected config are absent.
- Per-endpoint-success cost is total fixed-budget generation cost divided by final known successes (or unknown-completion bounds); it is NOT time-to-first-hit or cost to reach a fixed success level.
- One seeded trajectory per pair/method does not estimate restart/seed stability. Results apply to this fixed dev panel and target set.
- Most SNR values are below 10dB and some are negative. Equal Linf does not imply equal SNR or perceptual quality; no listening claim is supported.

## 复跑

```bash
python3 analyze_cost.py --snapshot /ABS/utlsablackbox_results_20261207 --out /ABS/cost
```

错误清单：无导出统计不一致。
