> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_acl2027/literature_zh.md`；源文件SHA-256：`37db9a4fdacf36779d70b9ef88b070cf77f6f8f439df66f4e650223e0d2b56e3`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Whisper 定向转录研究中的目标访问、计分单位与下游证据

截至 2026 年 11 月 26 日的焦点综述，面向本项目作者与语音技术审稿人。

## 摘要

Whisper 的公开研究已经覆盖指定转写、零目标查询迁移、通用转写抑制和物理传输。论文中同名的“成功率”可能以一条语音、一个目标命令、一个系统或一次开发配置为观测单位。UTLSA 历史记录中，同一英语源语音和目标文本对的九份配置记录有四份达到规范化全文词序列一致，原始字符串一致为零份。这个差异可以研究计分口径；评价新录音上的方法效果还需要独立证据。

## 问题与方法

RQ1 为公开研究已在什么目标访问条件、信道和统计单位上验证了 Whisper 的定向输出。RQ2 为全文匹配、识别退化和下游结果分别测量什么。RQ3 为本地档案能够增加哪类可核查证据。检索采用独立的三种视角，分别追踪最接近的攻防论文、语音测量与反例、真实产品流水线。查询包括 `Whisper targeted ASR`、`zero-query black-box speech recognition`、`universal acoustic adversarial ASR`、`Whisper hallucination evaluation`，再按已识别的作者、方法名及论文小节回查正文。优先核对出版社、ACL Anthology、ISCA、USENIX、PMLR、大学存档和作者全文。本次没有完成全部索引的系统筛选，检索缺口不能用来证明全球首创。

## 一、指定转写和黑盒访问

| 工作 | 已覆盖的贡献 | 与本项目的关键差异 |
|---|---|---|
| Olivier 与 Raj，Interspeech 2023；Olivier，CMU 博士论文 2023 | 白盒 Whisper 指定转写。博士论文 §6.2.2 在所测不同 Whisper 代理与目标模型组合上报告定向迁移阴性结果。 | 同家族跨模型效果已有人专门检验；本地的单个阳性个案不足以解释两项结果为何不同。[会议论文](https://www.isca-archive.org/interspeech_2023/olivier23_interspeech.html) · [博士论文](https://www.lti.cs.cmu.edu/people/alumni/alumni-thesis/olivier-raphael-thesis.pdf) |
| Guo 等，*Cybersecurity* 2023，Towards the Transferable Audio Adversarial Attack via Ensemble Methods | 研究代理集成向商业语音 API 的迁移。 | 代理组成、评估器与终点需逐项对齐。仅使用多个代理无法构成本文创新。[期刊全文](https://link.springer.com/article/10.1186/s42400-023-00175-8) |
| Fang 等，ACM CCS 2024，Zero-Query Adversarial Attack on Black-box Automatic Speech Recognition Systems | §5.2 规定单个候选按忽略大小写的整句匹配判断；每个命令任一候选达标即可记该命令成功。§5.9 在 large-v3 上报告 10/10 个命令成功。 | 直接覆盖黑盒 large-v3 指定转写。10/10 的命令覆盖与 4/9 的配置命中没有共同分母。[正式论文](https://doi.org/10.1145/3658644.3670309) · [作者全文](https://arxiv.org/html/2406.19311v1) |
| Zhang 等，USENIX Security 2024，LaserAdv | 包含 Whisper 的定向通用物理评测。 | 物理信道和人机设备设置须由实测支持，数字档案无法继承这些结论。[会议论文](https://www.usenix.org/conference/usenixsecurity24/presentation/zhang-guoming) |

Fang 等的正例与 Olivier 的阴性结果可以并存。前者问一组命令是否分别至少有一个命中的候选，后者分析特定代理和目标组合的迁移。两者的代理家族、目标版本及观测单位均有差异。三月记录只声明 large-v3 没有参加代理优化，研究笔记还记载了开发阶段的目标验证。因此本文可以说明目标在所存配置中的角色，无法继承 Fang 等的零查询设定。[CCS 正文](https://arxiv.org/html/2406.19311v1) · [CMU 论文](https://www.lti.cs.cmu.edu/people/alumni/alumni-thesis/olivier-raphael-thesis.pdf)

## 二、转录偏离与语义结果

| 工作 | 测量对象 | 对解读结果的影响 |
|---|---|---|
| Raina 等，EMNLP 2024，Muting Whisper | 跨话语的转写抑制、输出为空。 | 用指定句子替换、静音、源文本错误对应三个不同事件。[ACL Anthology](https://aclanthology.org/2024.emnlp-main.430/) |
| Reif 等，ACM AISec 2025 | Whisper 和 Wav2Vec 2.0 上跨输入的通用黑盒转写偏离，含朗读及合成海事语音。 | 其源文本 CER 回答识别退化问题。一个输出与源句完全不同，也可能和指定目标句完全不同。[作者归档](https://elib.dlr.de/222579/) |
| Hussain 等，ACL 2026，SoundBreak | 多模态任务上的非定向干预，并对 Whisper Large-v2 的转录退化做迁移测量。 | 系统任务失败、源转录退化、目标整句命中各有分母。[ACL Anthology](https://aclanthology.org/2026.acl-long.1275/) |

Manohar 与 Pillai 已经在多语言 ASR 中展示规范化对评分的影响，尤其是对印度文字书写系统。本例的增量是能逐条定位同一英语目标在何种计分变换后命中。SLURP 将场景、动作和实体分别标注；SemDist 验证 WER 与部分下游 NLU 表现之间的偏离；Liu 等直接比较参考文本和 ASR 转写所产生的助手回答质量。这三种证据依次需要词级参考、语义真值、下游回复；证明操作已经发生还需实际执行回执。[Manohar 与 Pillai](https://aclanthology.org/2024.emnlp-main.607/) · [SLURP](https://aclanthology.org/2020.emnlp-main.588/) · [SemDist](https://www.isca-archive.org/interspeech_2021/kim21e_interspeech.html) · [助手回答评测](https://www.isca-archive.org/interspeech_2024/liu24c_interspeech.html)

## 三、替代解释与部署证据

在自然语音上，Koenecke 等发现特定 Whisper API 版本会产生缺乏音频依据的短语；Barański 等在非语音输入上也观察到重复出现的无依据文本。HALAS 在真实语音上标注幻觉区间并特意富集模型间分歧，Jasiński 等复用其 large-v3 子集，因而两个研究不能充当独立发生率调查。现成幻觉率受人群、模型版本和采样影响，无法从本项目的历史命中数中扣除。对重复说话者或录音，ASR 分组重采样的前提是存在多个独立组。三月记录只有一组，本文不给出总体置信区间。[自然语音](https://doi.org/10.1145/3630106.3658996) · [非语音](https://arxiv.org/abs/2501.11378) · [HALAS](https://arxiv.org/html/2606.23048v1) · [检测研究](https://arxiv.org/html/2606.23060v1) · [分组重采样](https://www.isca-archive.org/interspeech_2020/liu20c_interspeech.html)

Home Assistant 的本地 Assist 可以选择 Whisper 做语音转文字，再交给后续处理组件，说明分阶段测量有真实产品背景。OpenAI 的 2025 年产品公告则比较了新一代转写模型与 Whisper 的普通 WER，评价对象和输入分布均有别于本地检查点的目标转录。产品可配置性、供应商基准与用户部署中实际发生的安全事件需要三类不同证据。[Home Assistant 配置](https://www.home-assistant.io/voice_control/voice_remote_local_assistant/) · [OpenAI 产品公告](https://openai.com/index/introducing-our-next-generation-audio-models/)

## 结论与开放问题

1. **RQ1** 已有论文覆盖 Whisper 黑盒指定转写与物理通用设置；同家族内的定向迁移也已有阴性先例。此次检索没有给 UTLSA 的独立算法优势提供证据。
2. **RQ2** 字符串、完整词序、源文本错误、动作标签和实际操作分别依赖不同真值。论文之间可比的前提是匹配规则、聚合层级、目标访问条件和对象一致。
3. **RQ3** 本项目能为一个历史个案提供去重后的候选计数、与源句的核对、跨档案音频指纹，以及同一回复在不同输出阶段的分批计分。影响仍未识别的因素包括成功时加载的代码、独立录音上的表现，以及改写音频与下游执行之间的直接对应关系。[本次复算](audit/README.md)
