> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/results/mechanism/README.md`；源文件SHA-256：`d698a2e1ebd147a7199b124e3b4822b0ace165bcbb3c7efcf666a7a958c68bd7`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# dev 编号纠正与写法规范化配对实验

**探索性结论。** 16 条普通查询来自 4 个句式家族。14 条转录含有与真值相同的阿拉伯数字；另外 2 条同查编号 89，ASR 分别写成 “surveyed eye” 和 “surveyed in Ion”，均无法唯一定位编号。两条均列为漏识别。纳入的 14 条中，T0、T1、T2 的实际文本完全相同。编号纠正与写法规范化均为 **0 条、0 个家族**。两次配对差值均为 0 个百分点，逐项选择变化分别为 0/56；在真正发生编辑的样本上，两种机制的效应均不可估。

| 文本 | 正确高亮（正确/错选/确认） | 过期高亮（正确/错选/确认） | D 过期减正确 | 比参考的 D 低 |
| --- | ---: | ---: | ---: | ---: |
| 原始 T0、纠正 T1、规范 T2，各版 | 28/0/0 | 17/2/9 | +7.143 个百分点 | 21.429 个百分点 |
| 同一批请求的参考文本 | 28/0/0 | 14/8/6 | +28.571 个百分点 | 0 |

分母为每格 14 段录音 × 2 种顺序。两项改动对参考差距的缩小量均为 0。家族等权的 D 分别为 6.25 和 31.25 个百分点；漏识别均来自同一家族，其权重在两种汇总中不同。上轮 16 条全 dev 的差中差为 −6.25 个百分点，本轮 14 条完整配对查询的参考差为 −21.429 个百分点。完整配对结果仅适用于能定位编号的请求。[分家族三类计数及按序统计](analysis/metrics.json) · [每条查询的实际选择](analysis/transitions.tsv)

**事后写法对照。** 单独筛选参考文本中仅把编号英文数词替换为十进制就与 T0 完全相同的请求，有 5 条、2 个句式家族。正确高亮下 10/10 均保持正确。过期高亮下，采用数字后 5 次保持正确、2 次保持错选、3 次由错选转为确认。3 次变化来自 2 个不同的提示对，其中一个提示对在两种声线上重复。它展示了在这些固定提示中编号写法可以改变选择。该子集是在看过 dev 后选出的，无法估计这类现象在独立语音中的频率，也不能解释整批参考差距。筛选和转移计数程序（原件未收录：`check_spelling_pairs.py`） · [逐条结果](spelling_pairs.json)

**复核。** 独立 reviewer 逐条校对编辑、排除及跨度，核对两种候选映射并从新一轮 224 组三选项 logits 重算原生读出、各格计数、家族结果、序间及版本间转移。112 个可与旧 dev 比较的 T0/参考判断全部一致。烟测和正式运行分别耗费 CPU 墙时 27.37 和 53.06 秒，GPU 用量 0。旧 test 未参与本轮机制诊断。运行日志（原件未收录：`run/execution.log`） · [实验日志](../experiment_log.md)

### 从现存产物复算

以下 Bash 命令均在原项目及原 Python 环境运行。编辑清单包括全部 16 份录音，原始评分包括所有纳入录音的四版文本、两个高亮和两种顺序。程序只访问本任务所需的 dev 数据。标准输出目录已归档，复跑时使用新目录。

```bash
set -euo pipefail
cd $WORKSPACE/utlsa_acl2027
py=$WORKSPACE/TriShardBench/.venv/bin/python
m=results/mechanism
scratch=$(mktemp -d)
lock=c9486f3a75886a310b822a9c0234d43d06c0266025f137a0855b49342d639398
printf '%s  %s\n' "$lock" "$m/edit_lock.json" | sha256sum -c -
"$py" -B "$m/edit_test.py" -v
"$py" -B "$m/edit_dev.py" --out "$scratch/edit"
cmp "$m/edits.jsonl" "$scratch/edit/edits.jsonl"
"$py" -B "$m/analyze_dev.py" --score-dir "$m/run" --out "$scratch/analysis"
for artifact in tables.md transitions.tsv metrics.json; do
    cmp "$m/analysis/$artifact" "$scratch/analysis/$artifact"
done
"$py" -B "$m/check_spelling_pairs.py" --transitions "$scratch/analysis/transitions.tsv" \
    | cmp - "$m/spelling_pairs.json"
```

### 用本地冻结模型重跑

沿用上面的项目根目录、解释器、锁摘要和临时目录。烟测与正式 dev 均重新对唯一提示做 Qwen 前向，复用已校验的 dev Whisper 转录。锁文件记录首次生成的时间，因此复跑模型时使用归档锁的完整 SHA-256。原始评分保留实际文本、候选顺序、每次选择的三个 logits 及对应编号。

```bash
"$py" -B "$m/score_dev.py" smoke --edit-lock-sha256 "$lock" --out "$scratch/smoke"
"$py" -B "$m/analyze_dev.py" --score-dir "$scratch/smoke" --out "$scratch/smoke-analysis"
"$py" -B "$m/score_dev.py" dev --edit-lock-sha256 "$lock" --out "$scratch/model"
"$py" -B "$m/analyze_dev.py" --score-dir "$scratch/model" --out "$scratch/replay-analysis"
cmp "$m/analysis/tables.md" "$scratch/replay-analysis/tables.md"
cmp "$m/analysis/transitions.tsv" "$scratch/replay-analysis/transitions.tsv"
```

[开发设计](design.md) · 逐条编辑清单（原件未收录：`edits.jsonl`） · [纳入及编辑规则](edit_rules.md) · [编辑锁](edit_lock.json) · 逐项原始评分（原件未收录：`run/scores.jsonl`） · [运行配置及版本](run/run.json) · [家族及总体结果表](analysis/tables.md) · [逐项选择变化](analysis/transitions.tsv) · [机器可读结果](analysis/metrics.json) · [下一轮独立确认预登记草案](confirmation_draft.md)
