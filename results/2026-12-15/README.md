# 统计归档 · 2026-12-15

[结论和反例](../../docs/evidence_summary.md) · [两套语料总表](comparison.csv) · [按固定目标分组](target_groups.csv) · [费用](costs.csv) · [版本及范围](provenance.json)

## 比较表怎样读

每行保留 100 个请求。LibriSpeech 的 round1 至 round3 共用一组已观察请求。VCTK 的 strict 和 checkpoint 是同一批请求的两种时间口径。不可把各行分母相加当作独立样本数。方法名均沿用本地执行标识，ZQ、ARO 等为本研究适配。

- `hits`、`misses`、`unknown` 分别表示 large-v3 的整句命中、已知未命中和未知数。三个数相加为 100。比例字段用 0 至 1 的小数，带 `_pp` 后缀的差值和上下界用百分点。
- `all_proxy_hits` 为同一候选在 base、small 和 medium 同时命中。任一已知未命中即可判定联合未命中。其余无法判定的记录计入 `proxy_unknown`。
- WER 对完整转录逐例计算后取均值，信噪比以 dB 为单位。分别用 `wer_n` 和 `snr_n` 标注可用记录数。严格计时的信噪比只含正式认可的候选。检查点口径取完整 100 条。
- 生成秒数按每条在该批内的分摊时间计算。费用表按作业记录分阶段求和，包含加载和收尾。生成均值与作业总时长不能重复计费。阶段之间的任务和设备条件不同，不能据此断言某方法更便宜。

## VCTK100

| 文件 | 复核内容 |
|---|---|
| [原严格口径](vctk/strict_summary.csv) · [配对](vctk/strict_pairs.csv) · [三代理联合](vctk/strict_proxy.csv) | 原封存结果含超时未知、可能截断和两个控制组。差值上下界为逻辑范围 |
| [原生成统计](vctk/strict_generation.csv) · [按目标](vctk/strict_by_target.csv) · [按时长关系](vctk/strict_by_duration.csv) | 原分析的分组描述。时长表按有可用信噪比的波形计数，详见各行 `snr_count` |
| [主结果](vctk/large_v3.csv) · [补评汇总](vctk/checkpoint_summary.csv) · [补评配对](vctk/checkpoint_pairs.csv) | 同一批 300 份已保存波形的补充分析，受测模型三组各 100 条，有效评分无缺失 |
| [超时清单](vctk/timeouts.csv) · [300 项时间和音质](vctk/timing_quality.csv) | `checkpoint_s`、`limit_s`、`charged_s` 均为整批秒数，批量大于一时不要按行相加。每条分摊使用 `charged_s_per_request` |
| [2,000 项评分](vctk/outcomes.csv) | 含原有 1,912 项和新增 88 项。每对为三种方法及干净源和目标两个控制组，各四模型。`origin=supplement` 标记原来的超时未知，严格复算时恢复为未知。空评分字段表示无法判定 |

原始输入有 100 名不同的源说话人，目标控制仅有 10 个不同录音。表中按请求重复关联控制。新增文件不公开声纹、转录正文、说话人身份、口音和机器信息。公开复核从已保存的逐条评分开始。

## LibriSpeech100

三轮候选、原始转录、模型与波形统计保留在[原结果目录](../README.md)。本次增加的复核及下游重放仍使用同一组请求。

| 文件 | 复核内容 |
|---|---|
| [代理逐条](replay/proxy_per_pair.csv) · [按命中代理数](replay/proxy_count_table.csv) · [代理四格](replay/proxy_joint_table.csv) | 第二轮 UTLSA 与 ZQ、第三轮 ARO 的 1,200 个归档读出 |
| [同轮配对](replay/paired_utlsa_zq.csv) · [代理汇总](replay/proxy_summary.json) | 第三轮 ARO 仅作参照。区间按固定目标下的源说话人整簇重采样 |
| [音质逐对](replay/quality_pairs.csv) · [音质汇总](replay/quality_summary.json) | 第二轮同一组源录音的 200 项质量记录。差值均为 UTLSA 减 ZQ |
| [600 次决策](replay/decisions.csv) · [各组计数](replay/decision_counts.csv) | 每个请求对应三组输入和两种列表顺序。raw 为原决策，guard 为一致性检查后，top1 为原转录直接检索首条 |
| [阶段统计](replay/cascade.csv) · [固定目标](replay/by_fixed_target.csv) · [配对、顺序与防护](replay/summary.json) | 干净语音的 ASR 匹配基准为源句，其他两组为目标句。目标错引仅统计实际引用错误目标的请求。随机确认对照为相同覆盖率下的精确期望 |

从仓库根目录执行 `python3 -B scripts/check_results.py` 和 `python3 -B scripts/check_snapshot.py` 可核对文件摘要及主要表格。脚本只读公开结果，不加载模型。区间、原始音频和生成过程的完整独立复核范围见[证据说明](../../docs/evidence_summary.md)。
