> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/FINAL_REPORT.md`；源文件SHA-256：`88c476f9fbe3acc7396eec6a5202be8abcfba56ba2485c93a7007faec772ae9b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 模块A本轮交付：公共开发未形成成熟的定向迁移优势候选

本轮按授权完成了LibriSpeech dev-clean小样本比较、CE/全帧消融、原RGE噪声诊断，以及两个独立编号的有界变体。**现有结果不足以确认UTLSA相对RGE适配版具有至少+10个百分点的整句迁移优势。** 事前开发门槛未达到，因此没有运行seed1重复或60对新test-clean确认；原60对合成确认及既有test保持原用途。此为登记停止规则下的负结果交付，不是正向优势确认。

## 主结果

相同六个源–目标对、六个不同源说话人；Whisper base/small/medium代理，large-v3受测；同GPU3、每对每方法300秒、ε=.025、单候选。目标为六条固定英语句子的eSpeak录音。源音频未裁剪；保留干净识别错误、全部失败及所有预定端点。下表主指标为小写英文词元序列整句完全匹配。

| 方法/版本 | base | small | medium | large-v3 |
|---|---:|---:|---:|---:|
| 原UTLSA目标前缀 | 1/6 | 1/6 | 3/6 | **0/6** |
| RGE共享Whisper适配 | 0/6 | 0/6 | 0/6 | **0/6** |
| DGWE共享Whisper适配 | 0/6 | 0/6 | 0/6 | **0/6** |
| 目标文字CE消融 | 5/6 | 3/6 | 3/6 | **0/6** |
| 全帧特征消融 | 1/6 | 2/6 | 3/6 | **1/6** |
| UTLSA-union-window-v1 | 1/6 | 2/6 | 3/6 | **0/6** |
| RGE-noise0适配变体 | 0/6 | 0/6 | 0/6 | **0/6** |

全部七方法×六对×三个端点×四模型共504格complete，未知/截断均0。这是6个独立对的相关测量，不能当作504个独立攻击。正式评分另外含48个干净源/目标对照。100/200秒所有方法的受测整句命中均0/6；唯一受测成功来自300秒全帧消融的05号，不能记到原UTLSA。

原UTLSA相对原RGE的主配对四格：双方命中0、仅UTLSA0、仅RGE0、双方均未命中6，描述差0个百分点。探索性六对结果不能给出有效总体优势判定，也不报告退化的[0,0]区间。严格原串敏感性下，300秒只有CE在三代理分别5/6、3/6、3/6，所有方法受测均0/6；原始空格和标点均保留。

[完整JSON/CSV/逐项转录与四格](final_synthesis/final-v1/results.md) · [独立原始核验：A18](independent_final_scoring_review.json) / [E2](independent_e2_scoring_review.json) / [E4](independent_union_scoring_review.json) / [E5](independent_noise300_scoring_review.json)

## 判读与适用范围

| 主张 | 证据与反例 | 当前判读 |
|---|---|---|
| UTLSA相对RGE的整句迁移优势≥10pp | 主比较双方0/6，无独立确认；不能用零差代替总体区间 | **证据不足** |
| 代理整句达成足以保证迁移 | CE代理5/3/3，而受测0；原UTLSA一对三代理都中仍受测失败 | 本设置存在明确反例；代理成功不足以保证迁移 |
| 有效前缀具有稳定优势 | 旧开发有局部信号，公共前缀0/6、全帧1/6；全帧在另一长源上又丢目标 | 不支持普遍前缀优势；总体差和稳定性证据不足 |
| 扩大窗口能修复尾随内容 | union三个端点受测均0/6，长源仍尾随内容/词错误 | 本分支未达推进门槛；不是总体等效性或唯一因果证明 |
| 原RGE噪声解释适配失败 | 两对20步去噪声改善clean CE，原噪声改善固定增强bank；六对300秒noise0仍代理全未中 | 支持局部优化取舍；不足以解释全部失败或证明适配充分 |
| 更低成本 | 同时限UTLSA完成更多更新；所有加载、保存、失败和评分有账 | 同等成功水平的成本优势不可估 |
| 跨输入/种子/说话人稳定 | 六个公共对无原版受测成功，未触发开发种子重复及独立确认 | **证据不足** |

RGE/DGWE沿用已发表集合策略，并在共享Whisper代理上适配。代码核验通过与取得有竞争力的适配性能是两件事；不能把本地低分写成击败作者完整系统。多代理、编码器余弦或本地重写本身不构成新的贡献。目标录音权限、原UTLSA的随机初值与RGE零初值均已登记；主比较衡量完整适配方案，不能归因于单一组件。

E4/E5的选择规则在新输出前固定。原RGE与noise0的代理命中均0/18，noise0仅因平均WER2.6800低于2.7409而优先排序；两者都没有达到两个不同对的代理目标门槛。union受测0/6，也不满足两个命中对及净增两个命中的门槛。[实际规则判定](development_selection_final.json)不启动重复或确认，且不根据受测分数挑弱基线。

## 成本与可复跑入口

本公共阶段14个唯一GPU作业：实测13,156.896785秒＝3.654694 GPU·h，保守记账3.72h。CPUuser7926.391430秒、system92.833006秒另列；这是GPU作业外层测得的CPU时间，不含另存日志的CPU准备/下载/审查。新查询579次，其中552正式读出、15小样本验证、12噪声诊断；代理441、受测138。408次旧行引用不新增查询/收费。生成阶段不使用受测模型，开发评分反馈用于后续变体设计的历史已记录，不能称整个开发零查询。

累计总账10.91/24 GPU·h，剩余13.09h；本轮15h额度已用3.72h，剩余11.28h。无未结算预约或活动GPU作业。保留剩余预算，不将负结果自动转为新一轮无界搜索。

[实测费用及逐端点CSV](cost_analysis/reports/v2_with_e5/report.md) · [累计账本](../budget.json) · [实际命令和失败日志](../../../experiment_log.md)

CPU复算命令，从本目录执行；新输出名须未存在：

```bash
PY=$WORKSPACE/TriShardBench/.venv/bin/python
$PY -B final_synthesis/synthesize.py --e5 "$PWD/noise300/stages/noise300-draft-v1/scoring/recovery-004.json" --out "$PWD/final_synthesis/recompute-001"
$PY -B cost_analysis/summarize.py --include-e5-stage "$PWD/noise300/stages/noise300-draft-v1" --out "$PWD/cost_analysis/reports/recompute-001"
$PY -B development_selection.py --union-canonical union_window/stages/union-dev-v1/scoring/recovery-003.json --noise-canonical noise300/stages/noise300-draft-v1/scoring/recovery-004.json --out development_selection_recompute-001.json
```

生成、评分的原命令与配置位于各stage的jobs/command、input_seal.json及[实验日志](../../../../utlsa_acl2027/results/experiment_log.md)；每轮原WAV、模型/代码/输入摘要、随机状态、检查点、原始token和资源日志均保留。重新生成是新的GPU运行，须单独记账，不能覆盖本轮产物。上述CPU入口不会运行模型或重新生成音频。

方法与结论稿：[方法](../../../../utlsa_acl2027/module_a_methods_draft.md)、[版本区别](../../../../utlsa_acl2027/module_a_method_versions.md)、[英文结果与边界](../../../../utlsa_acl2027/module_a_results_development.md)。

## 最有价值的后续对照（未执行）

下一项应区分目标录音可识别性与特征迁移限制，而不是继续增加ε或迭代。保留固定源音频与目标文字，事先确定两种目标录音条件（现有TTS与另一预定声线），记录时长/RMS和四模型干净转录；随后在相同生成预算下成对比较目标录音特征版本，并保留文字CE参照。录音条件及全部纳入规则必须在攻击输出前固定，不能仅保留干净识别正确或攻击成功的条目。如果更清晰的目标录音改善代理但仍不改善受测，支持继续研究迁移目标；若随录音条件稳定改变整句输出，则优先定位目标表示。它是后续协议建议，尚非本轮完成的证据，也不启用已保留确认集。
