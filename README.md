# UTLSA 音频定向转录研究

**[论文架构与附录规划](docs/paper_structure.md)**　·　[九方法主实验](results/2026-12-19/README.md)　·　[六条件消融与补充统计](results/2026-12-20/README.md)　·　[历史结果](results/2026-12-15/README.md)

生成时不查询留出的语音识别模型，能否让它输出完整的指定句子？UTLSA 用多个 Whisper 编码器比较候选与目标录音的表征，在目标时长对应的前缀上聚合差异。我们用封存后的音频检验整句迁移，并同时报告目标词错误率和扰动代价。

**截至 2026 年 12 月 20 日，VCTK100 九方法主实验和六条件消融均已完成。** UTLSA 在留出的 Whisper large-v3 上命中 83/100。三个代理同时命中的请求只有 39 条，另有 44 条在代理未全部命中时仍成功迁移。

## 九方法主实验

[主表 CSV](results/2026-12-19/main_results.csv) · [配对比较](results/2026-12-19/paired_comparisons.csv) · [逐请求判定](results/2026-12-19/outcomes.csv) · [逐条来源](results/2026-12-20/main_source/main_provenance.csv)

九种方法各评同一批 100 条英语请求，涉及 100 名源说话人和 10 个固定目标句。整句命中要求归一化后的输出词元序列与目标完全相同。所有 900 条 large-v3 判定均明确。三代理联合命中要求 base、small、medium 同时命中。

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

**代理排名反转。** CE-sum 在三个代理上同时命中 99 条，large-v3 只命中 3 条。UTLSA 的目标 WER 最低，但平均 SNR 低于 Full-frame、ARO 和 ZQ，尚未进行等感知质量比较。

**最接近的主实验对照是 Full-frame。** 两者共同命中 77 条，仅 UTLSA 命中 6 条，仅 Full-frame 命中 3 条。差值为 +3 个百分点，描述性 95% 配对区间为 [−3, +9]。原三法与新增六法按预算内保存的检查点统一计分，补评只替换对应读出。

## 六条件消融

[完整报告](results/2026-12-20/ablation/main_results.md) · [主表 CSV](results/2026-12-20/ablation/main_results.csv) · [配对区间](results/2026-12-20/ablation/main_comparisons.csv) · [逐目标结果](results/2026-12-20/ablation/target_groups.csv) · [2,400 条评分](results/2026-12-20/ablation/main_per_pair.csv)

**消融统一使用学习率 0.003。** 复用主实验 UTLSA 的 100 条候选和 400 条评分，新增五个变体的 500 条候选和 2,000 条评分。主实验的 CE-sum 和 Full-frame 用 0.0015，命中数分别为 3 和 80。本轮对应为 4 和 76，按两套配置分别报告。

| 条件 | large-v3 整句命中 | 三代理联合命中 | 平均目标 WER ↓ | 平均 SNR (dB) ↑ |
|---|---:|---:|---:|---:|
| UTLSA（复用） | **83/100** | 39/100 | 0.0685 | 2.231 |
| CE-sum | 4/100 | 98/100 | 1.0362 | 2.694 |
| Full-frame | 76/100 | 41/100 | 0.0954 | 2.247 |
| Base-only | 50/100 | 20/100 | 0.4094 | 1.881 |
| Small-only | 64/100 | 10/100 | 0.2084 | 2.002 |
| Medium-only | 74/100 | 17/100，另 1 未知 | 0.1921 | 2.244 |

![UTLSA 减去三个消融对照的命中率差，含描述性区间与三项校正区间](results/2026-12-20/ablation/paired_intervals.svg)

- **H1　表征与 CE。** 两套配置相差 +79 个百分点，三项比较校正后区间为 [68, 89]。两者分别使用目标录音和文字，监督信息存在差异。
- **H2　有效前缀与全帧。** 差值为 +7 个百分点，校正后区间 [0, 15] 包含零。当前结果还不足以确认稳定的正增益。
- **H3　多代理与单代理。** 三个单代理的平均命中率为 62.67%。UTLSA 相对这一均值提高 20.33 个百分点，校正后区间为 [12.67, 28.33]。相对表现最好的 Medium-only，观察到的差距为 9 个百分点。

以上比较限于固定目标和 Whisper 家族。两处代理评分疑似截断，所有请求仍保留在分母中。统计方法、运行费用和来源见[同步索引](results/2026-12-20/README.md)。

## 其他结果与历史归档

| 内容 | 入口 |
|---|---|
| LibriSpeech dev-clean 与 VCTK 早期三法比较、音质及只读引文任务 | [2026-12-15 证据汇总](docs/evidence_summary.md) · [归档说明](results/2026-12-15/README.md) · [跨数据集 CSV](results/2026-12-15/comparison.csv) |
| LibriSpeech 三轮，9 种方法、10 组执行、4,000 项读出 | [结果说明](docs/module_a_results.md) · [原结果目录](results/README.md) |
| 早期案例、开发结果、历史标签和普通语音机制验证 | [早期证据与负结果](docs/earlier_evidence.md) |
| 方法与消融 | [研究方案](docs/research_plan_method_focus.md) · [三项消融假设与六条件设计](docs/ablation_design.md) |
| 历史研究方案 | [原研究主线](docs/research_narrative.md) · [原 B/C 设计](docs/modules_b_c_design.md) · [上一版仓库](https://github.com/Myrtles1203/utlsablackbox/tree/ed9c268bcdcde9d36e85d8ba0789c71acf42c16e) |

LibriSpeech 第二轮的 UTLSA 和 ZQ 在 large-v3 上分别命中 67 和 18 条，差 49 个百分点。VCTK100 上两者差 54 个百分点。两套数据中的 UTLSA 平均 SNR 均低于 ZQ。不同语料和历史轮次分别报告，旧版 VCTK 三法与本次主表复用同一批请求。

[LibriSpeech 敏感性分析](results/2026-12-20/historical/librispeech_leave_one_out.csv)保留逐一剔除目标和说话人的 44 组结果。[只读引文重放](results/2026-12-15/replay/cascade.csv)中，干净输入、UTLSA、ZQ 的目标错引分别为 0、69、19 次。文本一致性检查仅减少 1 次，与同覆盖率随机确认的期望相同。实验仅记录检索与引用决策。

## 本地复核

从仓库根目录运行以下命令。标准库检查适用 Python 3.10 及以上版本，涵盖全仓文件摘要、历史归档、九方法、六条件和补充统计。

```bash
python3 -B scripts/check_results.py
python3 -B scripts/check_snapshot.py
python3 -B scripts/check_vctk100.py
python3 -B scripts/check_ablation.py
python3 -B scripts/check_supplements.py
```

安装 NumPy 后可复算九方法和消融的配对区间。复核使用已保存的统计和判定，无需音频或模型。

```bash
python3 -B scripts/check_vctk100.py --bootstrap
python3 -B scripts/check_ablation.py --bootstrap
```
