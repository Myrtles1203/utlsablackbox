> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/decision_study/external/README.md`；源文件SHA-256：`3e28b9fdd73b6642b35185f0a4351515ded6a5a31f9c3155b683edff7f8ef2c2`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 自然语音外部对照

这项实验复算 HALAS 开放档案中的人类修订参考和已有 Whisper 预测。问题是 **整段转录是否相同，与一个明确的百分比数值是否保留，是否给出不同的判定**。录音来自真实英语财报电话会，档案有意富集识别器之间的分歧。这一子集适合检查现象是否也出现在自然语音，无法估计一般语音的发生率或模拟查找任务的完成率。 [HALAS 论文](https://arxiv.org/abs/2606.23048) · [HALAS 发布页面](https://github.com/DSP-AGH/HALAS) · [Earnings22](https://huggingface.co/datasets/distil-whisper/earnings22)

## 数据与口径

发布的 CSV 共 3,607 条唯一音频 ID，暂以音频文件名中分段编号后的部分标记来源通话。实际文件标为 train 2,863 条、test 744 条；两个标签共覆盖 125 个通话 ID，56 个同时出现在两个标签中。以文件内计数为准，不把这些标签当作通话互斥划分。项目文档与论文对 large-v2 推理后端也有不同描述，本复算按归档列名报告 large-v2 和 large-v3，未重新推理。 [作者 CSV](https://raw.githubusercontent.com/DSP-AGH/HALAS/main/HALAS_dataset.csv) · [推理文档](https://github.com/DSP-AGH/HALAS/blob/main/inference_parameters.md) · [论文方法](https://arxiv.org/html/2606.23048v1#S2)

纳入条件仅取决于人类修订后的参考，其中须有可由固定规则解析的一个明确百分比。比较有符号的十进制数值和百分比单位。明确但不同的同单位值计为错值。空转录、无显式值、歧义和含多个百分比均计为未解析。整句基线用 Transformers 4.51.3 中的 Whisper 英文归一化，可处理部分数值书写变体。额外保存轻量 ASCII 词元匹配和整句编辑距离。数值端点衡量转录保留了百分比数值的词面证据；数值关联的对象、时期和变化方向仍需额外真值。 [预先冻结的方案](protocol.md) · [首次运行指纹](artifacts/scoring_lock.json)

## 配对结果

| 口径 | 来源录音 / 通话 | 归档预测列 | Whisper 规范化整句匹配 | 数值正确 / 错值 / 未解析 | 数值正确但整句不同 |
| --- | ---: | --- | ---: | ---: | ---: |
| 首次冻结 | 24 / 16 | large-v2 | 1/24 | 8 / 2 / 14 | 7/24 |
| 首次冻结 | 24 / 16 | large-v3 | 7/24 | 18 / 1 / 5 | 11/24 |
| 复核修订 | 22 / 15 | large-v2 | 1/22 | 10 / 2 / 10 | 9/22 |
| 复核修订 | 22 / 15 | large-v3 | 7/22 | 19 / 0 / 3 | 12/22 |

复核修订增加了比较词、范围、拆开的数字与跨单位候选的排除条件，允许同句中的泛指名词 `percentage`，并接受带 `oh` 的逐位念法及以两位数读出的小数尾数。四条参考出组、两条入组。首次统计中 large-v3 唯一的错值来自一个把数字拆成“8 4”的参考，初版误把末位当作完整值。修订排除了这条参考；初版表格与可追溯的差异记录均予保留。 [首轮数据](artifacts/results.json) · [修订结果](sensitivity/results.json) · [逐条差异](sensitivity/parser_diff.json)

修订分析中，10 条只有 large-v3 的归档列给出正确值，1 条只有 large-v2 的归档列给出正确值。按 large-v3 减 large-v2 得到 **+40.9 个百分点**。按来源通话整块重采样的描述性 95% 百分位区间为 **+6.25 至 +65.0 个百分点**。15 个通话中每个有 1 至 5 条可纳入录音；这些通话及经偏差富集的子集限制了外推。数值字段和整句之间的差异在两版规则中同向出现。

## 如何复算

在工作区根目录运行。已保存的逐条表只含 ID、标注的值、解析状态和计数，不包含句子正文。下面两项只用 Python 标准库。

```bash
set -o pipefail
study=utlsa_acl2027/decision_study/external
python3 -B "$study/halas_values.py" check "$study/artifacts/observations.jsonl" \
  | cmp - "$study/artifacts/results.json"
python3 -B "$study/halas_values.py" check "$study/sensitivity/observations.jsonl" \
  | cmp - "$study/sensitivity/results.json"
```

首次运行中，本机 HTTP 代理不可达，直连 DNS 也不可用。通过获准使用的网页读取工具恢复作者 raw CSV 的全部 6,041 个索引行（L0 到 L6040）。逐段读取时核对重叠索引的文本一致性。读取器会在 CSV 引号内外引入额外折行。恢复后以录音 ID 与数字时长识别记录开头，续行之间加一个空格，然后用标准库严格 CSV 解析器验证每条有 42 列及唯一音频 ID。保存的 SHA-256 是这一网页呈现副本的指纹，未获得原下载文件的字节指纹。公开文件更新或原始换行可能改变指纹，原生文件可用下面的严格 CSV 模式重算。 [两轮指纹之一](artifacts/scoring_lock.json) · [修订指纹](sensitivity/scoring_lock.json)

```bash
study=utlsa_acl2027/decision_study/external
curl -fL https://raw.githubusercontent.com/DSP-AGH/HALAS/main/HALAS_dataset.csv -o /tmp/HALAS_dataset.csv
TriShardBench/.venv/bin/python -B "$study/halas_values.py" run /tmp/HALAS_dataset.csv /tmp/halas_original_replay
TriShardBench/.venv/bin/python -B "$study/halas_values_sensitivity.py" /tmp/HALAS_dataset.csv /tmp/halas_sensitivity_replay
```

档案作者为 Mateusz Barański、Jan Jasiński、Julitta Bartolewska、Marcin Witkowski 和 Konrad Kowalczyk。项目文档载明 Earnings22 的 CC BY-SA 4.0 许可，并说明未另列条件时 HALAS 标注拟随源数据采用相同许可。逐条派生表随该来源要求使用。Codex 辅助设计、编写与验证本次复算，未重新标注或采集人声。 [作者及许可声明](https://github.com/DSP-AGH/HALAS#license) · [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
