# 公开结果数据与复算

数据来自同一组 LibriSpeech dev-clean 的 100 个源—目标对，覆盖 34 位说话人、10 个目标句。三个轮次共同构成 9 种方法、10 个方法执行版本，保留 1000 个候选与 4000 项正式模型读出。它们共享已观察的开发面板，不是三组独立确认样本。

| 文件 | 内容 |
|---|---|
| [inputs.json](inputs.json) | 100 条请求的公共语料参考、说话人编号、目标、时长和分组；无服务器路径 |
| [raw_readouts.jsonl](raw_readouts.jsonl) | 4000 条原始正式转录、native token IDs、截断标记与候选 SHA |
| [formal_outcomes.csv](formal_outcomes.csv) | 4000 条正式转录的词元命中、原串命中、WER 和候选身份 |
| [model_metrics.csv](model_metrics.csv) | 40 项轮次×方法×模型汇总，未知保留在请求分母 |
| [proxy_ensemble_metrics.csv](proxy_ensemble_metrics.csv) | 10 个执行版本的三代理同时／至少一个命中汇总 |
| [proxy_ensemble_per_pair.csv](proxy_ensemble_per_pair.csv) | 1000 个候选的代理集合逐项结果 |
| [generation_metrics.csv](generation_metrics.csv) | 原发布统计中的步数、归属生成费用、SNR 和 L∞ 标量 |
| [job_costs.csv](job_costs.csv) | 去除设备、服务器及作业标识后的逐 worker 费用标量 |
| [resource_summary.csv](resource_summary.csv) | 三轮 worker 总费用、CPU user/system 秒数；与单方法生成费用区分 |
| [waveform_verification.csv](waveform_verification.csv) | 服务器保存的 1000 条波形 SHA、能量与扰动记录 |
| [verification.json](verification.json) | 完整来源包的先前本地复核结果，范围含另 440 项干净对照 |
| [provenance.json](provenance.json) | 固定公开来源版本、轮次、数据范围和限制 |

`verification.json` 对应完整来源包的复核，不能把其中 440 项对照误读为本仓库另有导出文件。本仓库的独立复算对象是 4000 项正式读出；不调用语音模型。

## 三轮身份

- `round1`：UTLSA、RGE、DGWE、CE-sum、Full-frame，逐对执行。
- `round2`：UTLSA 批处理版与 ZQ 共享代理适配。
- `round3`：WWYPF、ARO、TimeShuffle 的目标整句／共享 Whisper 适配。

配置、初始化、调度、候选保存和辅助模型需求存在差异，跨轮结果按身份分别展示。方法的额外目标录音、WavLM、音素资源及候选选择要求见 [A 模块说明](../docs/module_a_results.md)。

## 计分

主指标把完整参考目标和完整实际转录都转小写，再按 `[a-z0-9]+` 提取词元；两个词序列完全相等才命中。它不是目标片段包含，也不等于原始字符串相等。

目标 WER 为目标参考词序列到实际转录词序列的最小编辑距离除以目标词数，可以超过 1。`mean_target_wer` 是有效请求的 WER 算术平均；`pooled_target_wer` 是这些请求的总编辑数除以总目标词数。截断读出在主命中统计中为未知，不参与已知 WER 均值；其原始文本与观测词指标继续保留。

`rate_lower=known_hits/n`、`rate_upper=(known_hits+unknown)/n` 是未知状态下的逻辑范围，不是置信区间。每个轮次×方法×模型的 `n` 均为 100。全体共有 14 项正式未知：round1 为 7，round3 为 7；round2 为 0。

## 可复查范围

```bash
python3 -B scripts/check_results.py
```

脚本逐项连接参考、原始读出、候选摘要与导出评分，并重算四模型和代理集合统计；还检查保存的波形能量与 SNR 的算术一致性。它不从音频重新计算 SNR：原始 WAV 不包含在此公开子集中。

生成成本表是归属到候选的阶段费用。模型加载、校准、准备、最终评分、失败与恢复等费用须结合完整执行账本；不能从该表推导完整项目费用，也不能把零生成期受测查询说成零攻击成本。
