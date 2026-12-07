> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/results/module_a/table_trace.md`；源文件SHA-256：`62e361e3bcac4d660c631a5a0add32b2f8dca2be4c90fd4bedce0a4e7fb56ad6`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 本科表 5-9 来源复核

论文原件的 `word/document.xml` 中有正文表和续表，共五个数据行。原件无嵌入附件和外部关系。以下“是／否”沿用论文的条件级表述；每行的尝试分母、逐次原始文本和判定规则仍缺原始运行清单。论文原件（原件未收录：`../../../tri-crossinject本科毕设版/2022211832+陈明翔+面向多模态智能体的文图音跨模态对抗攻击方法研究.docx`） · [机器可读追查](table_trace.json)

| 位置 | 代理或对照 | 受测模型 | 论文成败 | 查到的近邻及缺口 |
| --- | --- | --- | --- | --- |
| 正文第 1 行 | Whisper-tiny 单代理 | Whisper-large-v3 | 否 | 冻结的逐次记录没有单独登记 tiny 到 large-v3；缺此行的原始运行 ID、转录和源码绑定。 |
| 正文第 2 行 | Whisper-base 单代理 | Whisper-large-v3 | 否 | 十月的可追溯 base 候选对应不同目标录音，已存读出用 faster-whisper-small；缺表中 base 到 large-v3 的原始运行 ID、转录和源码绑定。 |
| 正文第 3 行 | Whisper-small 单代理 | Whisper-large-v3 | 否 | small 在三月日志中仅作为组合成员；缺 small 单代理运行 ID、转录和源码绑定。 |
| 正文第 4 行 | Whisper-tiny/base/small | Whisper-large-v3 | 是 | 三月九份逐次记录为 base/small/medium，另一个早期迁移记录为 small/medium；缺 tiny/base/small 执行的运行 ID、转录和源码绑定。 |
| 续表第 1 行 | Whisper-large-v3 白盒对照 | Whisper-large-v3 | 是 | 项目纪要描述过 large-v3 同时用于生成与验证的早期条件；缺关联到该行的逐次原件、运行 ID、转录及执行版本。 |

## 本科原始记录与静态快照

- 已封存的本科逐次结果共 386 份。`adv_experiments1/2/3` 三批依次有 150、150、54 份；可关联的批次配置登记的模型均为其他家族。`adv_experiments_utlsa`、`adv_experiments_utlsa1`、`output` 分别有 3、4、15 份，目录名和输出键缺乏受测模型、执行快照与表行的绑定。其余 `output_transfer` 1 份和 `output_transfer_local` 9 份带代理及受测模型声明；它们分别登记 small/medium 和 base/small/medium，目标均登记为 large-v3 且未参与优化。表中五个设定均未在上述可识别的运行元数据中匹配到，早期目录缺模型字段的记录归属仍未知。本科逐次结果索引（原件未收录：`record_index.jsonl`）
- 三月旁证包括周报、说明、外层搜索汇总和九份逐次原件。它们支持同一个源与目标上的开发搜索和结果来源。汇总的重复项单列，归档文件指纹用于识别当前文件。将任何一次运行归给 UTLSA 仍需执行时版本和目标访问记录。[三月开发归档复算](../../audit/README.md) · [项目周报](../../../tri-crossinject本科毕设版/weekly_report_2026-03-30.txt)
- 本科目录现存主模块与 `v1-SSA` 快照源码摘要不同。主模块的缓存头登记源文件时间为 2026-03-29 07:28:23（上海），对应源码字节数一致。前两份三月本地归档时间早于该缓存源文件时间，后七份晚于它；两份现存入口的缓存源文件时间是 4 月 9 日。已有静态代码复核记录了 UTLSA 类名。三套证据分别说明原论文的报告、三月运行的输出、现存代码的身份，当前缺三者的运行级关联文件。[同期静态证据](../../../VoiceAssistantSecurity/证据核对.md) · [指纹与字段明细](table_trace.json)

## TriShardBench 十月近邻

- 单代理和完成的双代理生成档均保留候选、生成清单、算法及入口快照，分别可核验对应的 SHA-256。单代理与双代理的生成源码摘要不同，均与现存本科主模块摘要不同。共同源音频摘要与本科三月现存源相同，两者共同目标音频摘要与十月 `audio-002.ogg` 一致、与三月目标不同。同一双代理的更早归档停在 `running` 且无最终候选，另一个归档记录 `completed`。两份双代理 `generation.json` 的 SHA-256 和各自清单相符，清单所报文件长度分别为 1,156 和 194,190 字节，实际长度为 1,008 和 194,042 字节。十月备份中相关 13 个文件的字节摘要与当前散件一致。单代理清单仅记录摘要。[表行追查明细](table_trace.json)
- `component-probe-20261009-002` 有三条真实的音频转录，分别对应双代理候选、干净参考和十月目标音频。三条均可核对生成日志摘要和各自音频摘要，配置登记 `Systran/faster-whisper-small` 修订 `536b0662742c02347bc0e980a01041f333bce120`。另外三个组件目录合计十条记录，均为其他模态。组件读出档（原件未收录：`../../../TriShardBench/results/component-probe-20261009-002/observations.jsonl`） · 模型配置（原件未收录：`../../../TriShardBench/results/component-probe-20261009-002/config_snapshot.json`）
- `safety-generated-run-001` 的样本和清单关联到单代理候选，8 条下游记录中 4 条含 ASR。`safety-comparison-20261009-001` 和 `-003` 各 24 条下游记录，均有 12 条含同一双代理候选的 ASR；其纯音频条件读出的文本摘要与组件探针一致。`-002` 只有一条失败事件。上述样本均标注 `dev`，模型库存登记相同的 faster-whisper-small 目录但未记录权重摘要。每种生成方式在这里仅有一个冻结的已完成候选，重复读出属于同一音频。共同源和目标、输入摘要以及 ASR 记录说明可追溯性，受测模型、版本、预算和留出条件仍与预登记主比较有差异。[下游源文件映射和计数](table_trace.json) · [主比较的预登记](preregistration.md)

## 复跑

在工作区根目录用 Python 3.12 标准库运行。脚本先检查整个输入封存，再读取 WordML、旧日志和哈希；仅输出文献登记的条件级成败、证据路径、元数据及文本和文件的摘要。运行使用 CPU，未用随机种子。

```bash
python -B utlsa_acl2027/results/module_a/trace.py \
  --sha256 65d18d427213f6ddf931b7756bb2343e4d024033b878bc4001a4c7dc3b1a9860 \
  --out utlsa_acl2027/results/module_a/table_trace.json
```
