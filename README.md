# UTLSA：音频定向迁移与级联助手风险研究

统一文档版本：**2026-12-07**。论文目标为ACL 2027，当前重点是完善模块A的方法、机制与公平比较。本仓库用于了解项目和查阅证据，运行代码、音频及大规模实验产物在[ModelScope](https://modelscope.cn/datasets/myrtles/utlsablackbox)。

UTLSA在冻结Whisper代理上优化每条源语音的受限扰动，观察未参与优化的Whisper能否输出指定整句。全文进一步区分：指定内容进入转录、模型改变选择、应用生成最终标签，分别需要什么证据。

## 当前结果与状态

| 模块 | 研究问题 | 截止本版的结果 | 当前边界 |
|---|---|---|---|
| **A：音频→转录** | UTLSA在同扰动和计算预算下的定向迁移效果如何？ | LibriSpeech dev-clean固定100对：UTLSA **63/100**，全帧38/100，CE 2/100，DGWE适配1/100，RGE适配1/100另1未知 | 强开发观察；未知阻断原RGE主比较区间，外部适配能力及独立确认仍需补证 |
| **B：转录/文本→回复标签** | 音频与文本的交互在哪一层出现？ | 历史16配对请求：原始回复交互0，应用最终标签交互+12.5个百分点 | 支持该批次层间差异；未证明同一次UTLSA候选导致实际执行 |
| **C：普通查询→目录选择** | 过期高亮的影响是否被普通ASR转录放大？ | 96段确认主交互−15.625个百分点；480段机制面板两项均信息不足 | 原正向放大假设不获支持；普通语音机制实验不能充当攻击确认 |
| **下一轮A：UTLSA / ZQ适配** | 换用共享Whisper代理后能否作公平比较？ | 六卡工程已上传，67项CPU测试通过，已校验交付SHA | **尚未运行真实预训练GPU实验，没有新ZQ成功率** |

100例主约束为绝对L∞ ε=0.05、每对每方法1500 GPU秒。UTLSA平均SNR为3.18dB；现有证据不支持不可察觉性。整句命中是小写英文词元序列完全相同，不是目标片段出现，也不表示现实动作执行。

## 建议阅读顺序

1. [项目全景](docs/01_project_overview.md)：研究目标、三个模块、数据与证据边界。
2. [论文架构](docs/02_paper_architecture.md)：章节、主次实验、贡献与尚缺证据。
3. [100例最新结果](docs/04_librispeech100_results.md)：效果、配对统计、成本、SNR与机制线索。
4. [进度与下一步](docs/08_progress_and_next_steps.md)：哪些已完成、哪些未运行，以及近期实验优先级。

## 按问题查阅

| 想了解什么 | 入口 |
|---|---|
| 新成员如何开始阅读、文件分布 | [阅读导航](docs/00_reading_guide.md) |
| UTLSA输入、损失、更新与方法版本 | [模块A](docs/03_module_a.md) |
| 63%意味着什么，能否说优于其他方法 | [100例结果](docs/04_librispeech100_results.md) |
| RGE、DGWE、ZQ、CE、全帧、SSA的区别 | [方法与基线](docs/07_methods_and_baselines.md) |
| 过期高亮、B/C关系、确认与错选 | [模块B/C](docs/05_modules_b_c.md) |
| 数据、下载、运行命令与预算 | [复现与数据](docs/06_reproduction_and_data.md) |
| 主张具体由哪份材料支持 | [证据与来源](docs/09_evidence_and_sources.md) |
| 整句命中、WER、SNR、有效帧是什么意思 | [术语与计分](docs/10_glossary.md) |
| 完整历史文档、旧协议和逐轮日志 | [来源归档目录](archive/INDEX.md) |

![五方法结果](assets/five_method_results.png)

图为原100例五方法统计的独立分析图。RGE未知保留为未知；次比较区间与原预登记规则见[结果说明](docs/04_librispeech100_results.md)。

## 运行工程与文档版本

GitHub当前版本整理为文档入口。原五方法执行代码、数据和统计仍在ModelScope；新ZQ工程位于其中的 `zq_attack_librispeech100/`，也可[下载独立包](https://modelscope.cn/datasets/myrtles/utlsablackbox/resolve/master/releases/zq_attack_librispeech100_20261207.tar.gz)。安装和六卡启动见[复现指南](docs/06_reproduction_and_data.md)。

`docs/` 是截至本版的统一说明；`archive/` 保留各来源文档的阶段性快照。旧文中的“当前”、参数、预算与待办不自动延续到今天。早期 `manuscript.tex/PDF` 尚未整合100例结果，仅作为[历史草稿](archive/utlsa_acl2027/manuscript.tex)保留。

源文件与归档副本的SHA、路径转换和遗漏原件说明见[source_manifest.json](source_manifest.json)。归档中的版本、检查点与种子数量不会增加独立实验样本数。

本版包含11篇统一专题文档，以及341份来源Markdown和161份关联附件。校验脚本需要Python3.9及以上，仅使用标准库。

```bash
# 在这个文档仓库核对本地链接、来源摘要及小表的主计数；不调用模型。
python3 scripts/check_docs.py
```

本次整理未运行GPU、未重新生成音频、未更改已登记研究协议。原项目与ModelScope交付保持原有版本；GitHub替换以普通提交保留历史。
