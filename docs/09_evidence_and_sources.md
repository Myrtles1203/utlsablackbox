# 证据与来源

`docs/`是统一说明，原报告和协议在[来源目录](../archive/INDEX.md)。原始音频、模型权重和完整GPU执行文件不属于这次文档汇编；运行材料仍在[ModelScope](https://modelscope.cn/datasets/myrtles/utlsablackbox)。

## 主张到原件

| 主张或问题 | 首选材料 | 复核限度 |
|---|---|---|
| 当前论文主线 | [统一论文架构](02_paper_architecture.md)、[原全文主线](../archive/utlsa_acl2027/论文主线与UTLSA证据.md) | 前者截止本版，后者是当时的章节/证据快照 |
| 100例主效果、四格及主分析 | [12月7日报告](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/100例五方法结果分析_20261207.md)、[统一主结果](04_librispeech100_results.md) | 统计可独立复算；原始WAV及全部执行凭据未随旧统计发布 |
| 旧统计汇总 | [模型–方法表](../evidence/librispeech100/method_model_metrics.csv)、[配对比较表](../evidence/librispeech100/paired_comparisons.csv) | 预登记分母及未知保留；不是本次重跑ASR |
| 费用与音质 | [生成表](../evidence/librispeech100/generation_metrics.csv)、[费用方法表](../evidence/librispeech100/cost_method_table.csv) | CPU/GPU费用不相加；原候选WAV缺失，SNR按导出RMS核对 |
| 数据身份 | [原数据说明](../archive/utlsa_reproduction/results/module_a_research/librispeech100/data/README.md)、[新ZQ输入核验](../archive/utlsa_zq_librispeech100/VALIDATION.md) | 主manifest与音频SHA不变；不把同源变体当独立对 |
| 旧实现与新实现 | [版本来源](../archive/utlsa_reproduction/results/module_a_research/method_and_version_evidence.md)、[原/当前执行链比较](../archive/utlsa_reproduction/results/module_a_research/comparison_prior_success_20261129/README.md) | 短GPU一致不等于历史长轨迹逐位恢复 |
| B层间交互 | [历史审计](../archive/utlsa_acl2027/results/audit/README.md) | 原始回复与最终标签分开；缺实际执行回执 |
| C原确认 | [确认报告](../archive/utlsa_acl2027/results/confirmation_report.md) | 普通语音独立家族，不能充当UTLSA确认 |
| C机制确认 | [480段报告](../archive/utlsa_acl2027/results/mechanism/confirmation/README.md)、[AI标注身份](../archive/utlsa_acl2027/results/mechanism/confirmation/annotations/identity.md) | 实际编辑少于门槛，两项均证据不足 |
| ZQ交付状态 | [新方案](../archive/utlsa_zq_librispeech100/README.md)、[协议](../archive/utlsa_zq_librispeech100/docs/PROTOCOL.md)、[CPU验收](../archive/utlsa_zq_librispeech100/VALIDATION.md) | 共享Whisper适配，未实测新GPU效果 |
| 逐轮命令与失败 | [实验日志](../archive/utlsa_acl2027/results/experiment_log.md) | A27是100例收回分析，A28是ZQ工程交付；不是新的GPU轮次 |

## 汇编范围

本次收集五个来源目录内的项目Markdown：`utlsa_acl2027`、`utlsa_reproduction`、`utlsa_zq_librispeech100`、`VoiceAssistantSecurity`、`tri-crossinject本科毕设版`。保留来源层次而不把多个历史“当前进度”合并为新状态。

排除第三方依赖目录、环境、缓存和上游代码副本。补入文档直接关联且大小合适的表格、JSON、图与历史论文草稿。原始DOCX、WAV、权重、全部检查点及大执行日志留在原工程或ModelScope；未收录链接明确改成原件文字提示。

[source_manifest.json](../source_manifest.json)为每个归档文件记录源路径、源SHA、分发SHA、字节数及类别。归档Markdown添加阶段提醒与导航，工作区绝对路径改为 `$WORKSPACE`，本地链接重定位；因此源SHA和分发SHA可以不同。

小表的源/分发摘要另见[evidence_manifest.json](../evidence/evidence_manifest.json)。所有数字依据原实验报告；复制文件不新增实验单位。图表是已有分析产物，没有为这次整理重跑模型。

## 如何处理不同口径

1. 先明确具体实验版本，再选择对应数据与统计协议；不能拿旧300秒/.025配置解释新1500秒/.05结果。
2. 历史4/9是一对输入上的九次开发记录；100例和C的家族样本另计。
3. 旧100例的CR2分析与新ZQ的说话人bootstrap分别记录，不互相回填。
4. 缺失、未知和算法失败按原规则保留；强观察差异和正式门槛判读可以同时成立。
5. 论文文献和外部基线身份见[方法与基线](07_methods_and_baselines.md)，不跨不同载体与成功分母排名。

## 验证命令

```bash
python3 scripts/check_docs.py
```

检查本地链接、归档分发SHA、证据摘要和五方法large-v3主要计数；不联网、不运行模型。外部网页是否持续可用及目标服务器GPU环境不在该命令范围内。
