> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/baseline_sources.md`；源文件SHA-256：`5a2ee1ec571283cdec29c582e004b5a948bc490d704fa8a07582413477e15deb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 模块A外部方法与来源核查

核查日期2026-11-27；独立researcher a9_baselines一手检索，根代理整合。公开论文中的成绩不直接与本地尝试分母比较。本文件不是已运行的baseline结果。

| 方法 | 与当前问题的关系 | 当前可复现状态 |
|---|---|---|
| Fang等ZQ-Attack，CCS2024 | 目标全句、生成阶段零受测查询、跨模型转移；最接近的外部比较候选 | 作者论文给出顺序记忆梯度等定义，但缺多个数值参数，未定位作者实现。四个NeMo代理未在当前环境安装；本研究适配须显式命名 |
| Ziv等U-TLSA，arXiv2025 | 冻结encoder、目标音频逐帧余弦、波形扰动Adam和L∞已出现 | 原文是通用扰动、可访问受测encoder；本地逐输入、多Whisper代理、有效帧mask及受测排除条件不同。不能称完整同算法或把共有核心当新颖 |
| Guo等RGE/DGWE，2023 | 历史代理集合迁移方法，有作者源码 | 旧TF/Kaldi/Lingvo环境；代码有在线ASR查询和作者本地对齐文件，不能原样作为当前零查询、全离线baseline |

一手来源：[ZQ方法及实验](https://arxiv.org/html/2406.19311v1)、[CCS录用目录](https://www.sigsac.org/ccs/CCS2024/program/accepted-papers.html)、[U-TLSA方法](https://arxiv.org/html/2512.23881v1#S3)、[Guo论文](https://link.springer.com/article/10.1186/s42400-023-00175-8)、[Guo作者仓库](https://github.com/sveapp/transferability_ensemble/tree/41ef4d5d9310eb20a2cf40b8347b2b20f3264d97)。ZQ核读版本为arXiv v1，正式ACM PDF未核读，不能推断版本完全相同。

## ZQ适配前必须报告的缺口

原文使用CTC/RNN-T训练目标、相对幅度及MFCC损失、顺序历史梯度；初始化搜索目标录音位置和强度，候选需代理一致命中。原文没有给alpha、eta、epsilon、两损失系数、总步数、搜索步长、Gaussian方差的数值，MFCC对齐和除零规则也未充分明确。因此自行设值不能标成作者默认配置。

当前`zq_adapter/`仅准备本地适配实现：保持顺序历史梯度框架；共同绝对L∞和时间上限、固定最终候选；替换为已有离线CTC及Whisper代理；目标录音缩放初始化需预先登记。适配会改变原方法的代理分布、初始化搜索和收集规则，正式结果应称`ZQ-inspired-local-v1`，不足以断言优于原版ZQ-Attack。方法公平性只在已明确的共同约束、输入权限和预算内成立。

NeMo工具许可和模型许可分别核查：[NeMo v1.23.0注册表](https://github.com/NVIDIA-NeMo/Speech/tree/d2283e3620cd7f99dbe29fdf079757ab9f6cdf01/nemo/collections/asr/models)。该版本注册表可映射论文模型家族，但论文未给checkpoint修订号，不能据模型名声称恢复作者权重。

## 当前方法身份

现存旧源码是本地实例化算法的依据，未恢复历史执行快照。重写v1保留有效帧余弦、三代理loss求和、Adam及投影；真实GPU短轨迹核验已完成。A10的全帧和decoder CE属于机制对照。后续任何新初始化、损失或代理修改须另命名，不能回写成历史UTLSA。

当前可探索贡献是这些设置变化是否带来可重复的有效性、成本或迁移差异，或形成清楚的迁移失败边界。结论必须等新实验和独立确认；文献归属不取决于是否观察到正结果。

## 2026-11-27补充新颖性检索

以下是扩大一手检索后的相关工作，不改变已冻结的开发实验。没有找到某个措辞不构成不存在先例的证明，暂不声称有效帧mask本身首创。

| 工作 | 实际相关机制 | 与本轮的关键区别 |
|---|---|---|
| AudioShield / Whispering Under the Eaves，USENIX2025 | 自编码器潜空间通用扰动、目标特征余弦适配与ASR训练损失；作者公开仓库 | 潜码经解码器重建，主要保护成功按CER≥50%判；不是本轮受限波形完整目标词序终点，不能直接拿成功率对比 |
| SoundBreak，ACL2026 | 音频encoder余弦与输出/注意力/隐状态目标的对照；报告模型间迁移有限 | 非定向三模态任务，余弦使扰动表示远离干净表示，区别于靠近指定目标录音；已有逐位置聚合encoder目标，不能把泛称“encoder比输出有效”当新发现 |
| Beyond Waveform Robustness，arXiv2026 | SSL特征空间扰动及vocoder重建，Whisper-small代理向黑盒迁移 | 主要WER和重建音频设置，与绝对波形L∞、整句指定目标终点不同；不能当当前近邻同约束结果 |
| Muting Whisper，EMNLP2024 | 学习可前缀添加的短通用音频片段，使Whisper停止转录 | 目标是静音/终止而非任意完整目标句；支持相关工作中区分终点 |

核验来源：[AudioShield正文及方法/指标](https://www.usenix.org/system/files/conference/usenixsecurity25/sec25cycle1-prepub-743-jin-weifei.pdf)、[作者仓库](https://github.com/WeifeiJin/AudioShield)、[SoundBreak正式论文](https://aclanthology.org/2026.acl-long.1275.pdf)、[Feature-Vocoder作者预印本](https://arxiv.org/html/2606.05678v1)、[Muting Whisper正式论文](https://aclanthology.org/2024.emnlp-main.430.pdf)。另检索到TFPA 2026出版社条目，正文403未能核读，不据摘要认定其访问权限或可替代本轮基线。

因此，更具体的可检验问题应是：在逐输入、同Whisper代理集合、严格受测排除和同生成时间下，目标录音有效帧约束能否改变完整目标转录的迁移，且在新的固定合成面板得到确认。一般的迁移困难、encoder目标或特征适配均已有文献背景。本地适配基线若过弱或偏离原作，必须把结论限制为该适配版本，不能据此宣布优于领域最优方法。


## 2026-11-28实现核查与设计更新

Guo作者固定版本41ef4d5d9310eb20a2cf40b8347b2b20f3264d97的Ensenmbleattack.py中，已核路径的在线转录调用仅写日志，返回值丢弃，并未反馈梯度或选择；不能因为存在API代码就排除RGE/DGWE。移除云日志可保留该路径的优化。原论文另有生成期间查询的因素实验，需逐实验区分。默认RGE每轮仍为三代理各算五次梯度，归一化/动量后随机取一个方向，不能按一模型反传计费；DGWE需稳定实现指数权重以免下溢。

新设计优先研究RGE共享Whisper适配：不同代理/目标损失的改动必须明示，不称原作者完整复现。ZQ局部适配尚未建立代理目标，留在诊断；Olivier2022保留验证代理选择才接近其原设计。全文设计与有限预算见../../../utlsa_acl2027/A模块重设计_20261128.md；这是设计提案，未放行新实验。
