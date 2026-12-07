> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/README.md`；源文件SHA-256：`d05382c36fe3b488441ec606c95366b0bc387942ded59b0ccbfa17859634f0ea`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 100例五方法结果已下载与复算（2026-12-07）

[完整中文分析](100例五方法结果分析_20261207.md) · [主图PNG](root_reanalysis/five_method_results.png) / [PDF](root_reanalysis/five_method_results.pdf) · [目标录音诊断图](root_reanalysis/target_transcription_diagnostic.png)

ModelScope固定提交28302c1d100f61c3421559f5fa989641a3ec9a11，实验exp-20261202T035713Z-ab7058ae。只读快照位于同一工作区utlsablackbox_results_20261207，13CSV、汇总JSON、报告、ZIP及LFS实际内容已下载；17publication SHA/18SHA256SUMS/ZIP16文件均匹配。

large-v3：UTLSA63/100、RGE1/100+1未知、DGWE1/100、CE2/100、full38/100。2440原文指标、网格/映射/分母与全部发布汇总可复算，无差异。主RGE比较按原协议因未知无CI、差值逻辑范围61–62pp；full次比较+25pp、描述性95%区间[13.58,36.42]pp。

本轮新增探索诊断：UTLSA候选与对应模型干净目标录音ASR读法相同数57/85/99/72（base/small/medium/large），对原指定文字仍19/34/59/63。不能替换主指标。目标01/04的目标录音误读可解释部分不命中，待受控验证。

目录：

- independent/：独立从2440原文复算、dense矩阵CR2、分组/四格及SHA，含脚本/JSON/CSV/日志。
- cost/：572job费用、500候选、同卡轮转/预算/初态步骤、100源SHA、SNR代数一致性；含复跑代码/表。
- analyze_returned.py与root_reanalysis/：来源封存、探索性诊断和PNG/PDF/SVG图。
- analysis_scope.md：本轮范围及后验分析标签。
- external_compute_import.json：单列外部服务器已运行218.194346GPU关联h，历史28.51合246.704346；不改写旧30h本机预算，不自动授权新计算。

核验限制：只有statistics_only发布，未取到候选WAV、native token IDs、canonical JSON、正式/校准stage seals、selected config、实际模型环境和原始计时；不能将发布端波形/执行链核查冒称本地已重做。RGE/DGWE为适配基线，代理有效性未建立；full与UTLSA所选LR不同，25点非纯有效帧因果效应；无独立确认、跨seed稳定性或不可察觉性证据。

本轮没有运行模型/GPU，没有向任何远端写入分析。下一步是补少量执行原件，随后有界同LR帧mask对照、RGE/DGWE代理正对照和新数据独立确认；不是立即重复100例。
