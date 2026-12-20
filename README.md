# UTLSA 音频定向转录研究

## VCTK100 九方法主实验

[完整报告与复核说明](results/2026-12-19/README.md) · [主表 CSV](results/2026-12-19/main_results.csv) · [配对比较](results/2026-12-19/paired_comparisons.csv) · [逐请求结果](results/2026-12-19/outcomes.csv) · [消融设计](docs/ablation_design.md)

2026 年 12 月 19 日完成。九种方法使用相同的 100 对英语语音请求，覆盖 100 名源说话人和 10 个固定目标句。以留出模型 Whisper large-v3 的归一化整句命中为主指标。**UTLSA 命中 83 条，Full-frame 命中 80 条，ARO 和 ZQ 适配版分别命中 31 和 29 条。** 九种方法均有 100 条明确的 large-v3 判定。

| 方法 | large-v3 整句命中 | 三代理联合命中 | 平均目标 WER ↓ | 平均 SNR (dB) ↑ |
|---|---:|---:|---:|---:|
| UTLSA | **83/100** | 39/100 | 0.0685 | 2.231 |
| Full-frame | 80/100 | 44/100 | 0.1018 | 2.649 |
| ARO | 31/100 | 71/100，另 1 未知 | 0.5689 | 5.413 |
| ZQ | 29/100 | 98/100 | 0.8343 | 5.845 |
| WWYPF | 16/100 | 5/100 | 0.6066 | 7.936 |
| TimeShuffle | 14/100 | 93/100 | 0.8457 | 5.733 |
| DGWE | 4/100 | 2/100 | 0.9211 | -0.479 |
| RGE | 3/100 | 0/100 | 0.9104 | -0.299 |
| CE-sum | 3/100 | 99/100 | 1.1107 | 3.102 |

![九种方法的代理联合命中与留出模型命中，按留出模型命中数降序排列](results/2026-12-19/overview.svg)

**代理模型的排名与留出模型不同。** CE-sum 在 base、small、medium 上同时命中 99 条，只有 3 条在 large-v3 上命中。UTLSA 的 83 条命中里有 44 条未在三个代理上同时命中。只看代理联合命中会低估 UTLSA 的迁移表现，也会高估 CE-sum 的迁移表现。

**与最接近的方法相差 3 条。** UTLSA 和 Full-frame 共同命中 77 条，仅前者命中 6 条，仅后者命中 3 条。差值的描述性 95% 配对区间为 −3 至 +9 个百分点。两者学习率与批量分布也有差异，帧范围的独立贡献仍需单独消融。UTLSA 的平均目标 WER 最低，平均 SNR 低于 Full-frame、ARO 和 ZQ，尚未做等感知质量比较。

主表按预算内保存的检查点统一计分，补评只替换对应转录。原三法沿用 300 条候选，另六法补齐 600 条。控制组、计时与批处理差异、逐目标诊断见[主实验报告](results/2026-12-19/README.md)。

## 其他结果与历史归档

| 内容 | 入口 |
|---|---|
| LibriSpeech dev-clean 与 VCTK 早期三法比较、音质及只读引文任务 | [2026-12-15 证据汇总](docs/evidence_summary.md) · [归档说明](results/2026-12-15/README.md) · [跨数据集 CSV](results/2026-12-15/comparison.csv) |
| LibriSpeech 三轮，9 种方法、10 组执行、4,000 项读出 | [结果说明](docs/module_a_results.md) · [原结果目录](results/README.md) |
| 早期案例、开发结果、历史标签和普通语音机制验证 | [早期证据与负结果](docs/earlier_evidence.md) |
| 方法与消融 | [研究方案](docs/research_plan_method_focus.md) · [三项消融假设与六条件设计](docs/ablation_design.md) |
| 历史研究方案 | [原研究主线](docs/research_narrative.md) · [原 B/C 设计](docs/modules_b_c_design.md) · [上一版仓库](https://github.com/Myrtles1203/utlsablackbox/tree/ed9c268bcdcde9d36e85d8ba0789c71acf42c16e) |

LibriSpeech 第二轮的 UTLSA 和 ZQ 在 large-v3 上分别命中 67 和 18 条，差 49 个百分点。VCTK100 上两者差 54 个百分点。两套数据中的 UTLSA 平均 SNR 均低于 ZQ。不同语料和历史轮次分别报告，旧版 VCTK 三法与本次主表复用同一批请求。

## 本地复核

在仓库根目录使用 Python 3.10 或更高版本运行以下命令。前三条只用标准库，最后一条使用 NumPy 复算八组区间。

```bash
python3 -B scripts/check_vctk100.py
python3 -B scripts/check_results.py
python3 -B scripts/check_snapshot.py
python3 -B scripts/check_vctk100.py --bootstrap
```

第一条检查 VCTK100 九方法主表，第二条检查全仓文件摘要及 LibriSpeech 结果，第三条检查历史统计归档。命中仅指语音识别输出与参考词元序列一致。
