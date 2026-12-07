> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/results_e5.md`；源文件SHA-256：`8f6633913f08f4988e457a802d1a1c905800dc7e432cc317669c8140cbdc93a7`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# E5：去除RGE训练噪声未恢复公共开发整句成功

RGE-sharedWhisper-noise0-300-v1在原六对LibriSpeech dev-clean、ε=.025、每对300秒下运行。仅将均匀噪声幅度改为0，保留dropout=.5、零初值、私有随机序列、三代理各五梯度、动量、随机梯度选择及sign-Adam。它是本研究共享Whisper适配的单因素变体，不是原作者完整系统。

100、200、300秒所有模型（base/small/medium/large-v3）均0/6整句命中。72新读出全部complete，unknown0、truncated0，原串匹配0；144旧行直接引用。三代理18格是相关读出，独立对数仍6。

按新结果前冻结的代理词典序，两版三代理同时命中对数及总代理命中均为0。噪声0的代理平均WER2.680004409略低于原版2.740850970，因此得到候选排序优先，但没有达到至少两个不同对代理命中的最低开发条件。扩大窗口UTLSA的受测0/6也未达到自身推进条件。停止噪声和窗口分支，不追扫dropout、学习率、噪声幅度或重启，不启动seed1重复或新确认。

两次生成与一次评分共1832.399031154秒（实测.509000 GPU·h），保守记账.52h。CPUuser1310.097038秒、system13.871629秒单列。54proxy+18victim新查询均在候选封存后；生成期受测查询0。原结果与全部负配置保留。

这表明E3的短轨迹clean CE改善没有在本批300秒预算内转化为整句目标达成；不能据此声称去噪声普遍无效、已经找到唯一失败原因，或用该低分证明超过原作者RGE。相对+10pp优势与成功归一化成本仍为证据不足。

[原始报告与逐项转录](noise300/stages/noise300-draft-v1/report-final/report.json) · [独立原始核验](independent_noise300_scoring_review.json) · [冻结规则的实际判定](development_selection_final.json)

复算（CPU，cwd public_benchmark/noise300；使用新的output-dir）：

```bash
$WORKSPACE/TriShardBench/.venv/bin/python -B report.py --stage-dir stages/noise300-draft-v1 --canonical stages/noise300-draft-v1/scoring/recovery-004.json --output-dir stages/noise300-draft-v1/report-recompute-001
```

同一输出目录不能覆盖；首次运行已保存为report-final。完整命令、模型/输入/代码SHA及费用见stage与experiment_log.md。
