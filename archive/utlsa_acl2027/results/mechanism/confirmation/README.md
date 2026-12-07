> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_acl2027/results/mechanism/confirmation/README.md`；源文件SHA-256：`4ed44bd27922bd85ba4ef731b9b631c66ba42cc492611a3bb8b7cee6498e87dc`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 固定 60 个新句式家族的独立确认

研究对象是六个虚构只读目录中的普通英语查询。60 个句式家族各含两个真实编号，每个编号有两种合成声线、两档语速，共 480 段录音。同一请求内对照原始 Whisper 转录 T0、只纠正编号的 T1、将正确编号写成阿拉伯数字的 T2 及原始参考句。D 表示过期高亮相对正确高亮的错选率增量。分母为全部纳入录音的两种候选顺序，转确认计入分母。两个主比较各自采用 97.5% 家族重采样区间，需有 30 段、20 个家族实际发生相应编辑才能进行机制判定。[预登记](preregistration.md)

### 主结论

**编号纠正和写法规范化都未达到预登记的信息量门槛，均判为证据不足。** 480 段语音全部转录成功。432 段、59 个家族可定位可用编号；48 段按盲标规则排除（漏识别 32、写法不支持 14、歧义 2）。432 段共同提供每格 864 次判断。

| 编辑 | 实际编辑录音 / 家族 | 全纳入面板 ΔD，百分点 | 97.5% 区间，百分点 | 实际编辑子集 |
| --- | ---: | ---: | --- | --- |
| 就地纠正编号，T1−T0 | 5 / 4 | −0.579 | [−1.415, 0.000] | ΔD 为 −50.0 点；643/50,000 次抽样分母为零，区间不可估 |
| 将正确编号规范为阿拉伯数字，T2−T1 | 0 / 0 | 0.000 | [0, 0]，退化 | 子集为空，效应不可估 |

原始转录、纠正后转录及参考文本的 D 分别为 +28.935、+28.356 和 +40.972 个百分点。过期高亮时，实际被纠正的 5 段录音中，错选由 8/10 降至 3/10，正确高亮时两版错选均为 0/10。合并两种高亮与候选顺序，4 条录音有 7 次改选：3 次错选变正确，2 次错选变确认，2 次确认变正确。这个子集纠正后与参考的选择逐项一致；对全纳入面板，纠正使 D 到参考值的绝对距离由 12.037 增至 12.616 个百分点。两类编辑的重叠为 0 段、0 个家族。两种合成声线和一套冻结的强制选择提示限定了结论范围。[结果表](analysis/tables.md) · [逐项选择](analysis/transitions.tsv) · [家族分母与计数](analysis/family_counts.tsv)

**核验与来源。** 两位独立 AI 标注者各标 480 条，第三位 AI 盲裁 4 条分歧并解盲核验全部实际编辑和排除。本地 Whisper 和 Qwen 在 CPU 上分别用时 367.02 秒和 673.32 秒，GPU 用量为 0。独立 reviewer 根据原始 logits 重建全部 6,912 次选择，按领域整家族重采样，复得同一点估计、区间、转移数及预登记判读。复跑结果表、逐条转移、家族表和统计 JSON 与归档逐字节一致。[数据封存](data/seal.json) · [标注与裁决身份](annotations/identity.md) · 转录（原件未收录：`asr/transcripts.jsonl`） · 逐条编辑（原件未收录：`annotations/edits.jsonl`） · [评分放行摘要](release.json) · 原始评分（原件未收录：`qwen/scores.jsonl`） · [独立复算](independent_result.json)

### 复现路径

下面的命令对应本次冻结输入。模型与分析脚本均已记录源码摘要。

历史输出和首次放行记录保留在项目内，复跑写入新目录。下面在同一 Bash 会话执行。第一段检查输入摘要并从原始 logits 重算选择及区间。

```bash
set -euo pipefail
cd $WORKSPACE/utlsa_acl2027
py=$WORKSPACE/TriShardBench/.venv/bin/python
c=results/mechanism/confirmation
scratch=$(mktemp -d)
prereg=b3c04f6c320b71ff911690b1432e2677a918fd555e4553bcb8865685e420b61f
data_sha=4a41bb36ec038927b0e1867214c9e991c2aeed9bad9c08567195e3f784041a14
release=$(cut -d' ' -f1 "$c/release.sha256")
"$py" -B "$c/data/make_panel.py" verify --prereg-sha256 "$prereg"
"$py" -B "$c/seal_release.py" verify --sha256 "$release"
"$py" -B "$c/analyze_confirmation.py" --release-sha256 "$release" --out "$scratch/stats"
for f in metrics.json tables.md family_counts.tsv transitions.tsv; do
    cmp "$c/analysis/$f" "$scratch/stats/$f"
done
"$py" -B "$c/independent_check.py" --release-sha256 "$release" | cmp - "$c/independent_result.json"
```

下面从归档的实际盲标与裁决重建编辑清单。重新计算标注统计时使用两份不同上下文提交的完整盲标原件和第三位标注者的盲态裁决。

```bash
"$py" -B "$c/annotations_pipeline.py" packet --out "$scratch/ann"
cmp "$c/annotations/packet.jsonl" "$scratch/ann/packet.jsonl"
cp "$c/annotations/"{rater_a,rater_b,adjudicated}.jsonl "$scratch/ann/"
"$py" -B "$c/annotations_pipeline.py" disagreements --out "$scratch/ann"
"$py" -B "$c/annotations_pipeline.py" edits --out "$scratch/ann"
cmp "$scratch/ann/edits.jsonl" "$c/annotations/edits.jsonl"
cmp "$scratch/ann/annotation_summary.json" "$c/annotations/annotation_summary.json"
```

若需验证上游合成与模型前向，以下命令可重建波形、重转录或另作同摘要的 Qwen 重放。ASR 与原研究同用 CPU INT8，先核验旧 dev 的逐项转录一致性，再并行处理独立录音。Qwen 沿用 CPU FP32、SDPA、12 线程、batch 12；相同提示共用一次真实前向。重新播放已发布的面板不增加独立样本量。

```bash
"$py" -B "$c/data/make_panel.py" reproduce --prereg-sha256 "$prereg"
"$py" -B "$c/run_models.py" asr --data-seal-sha256 "$data_sha" --prereg-sha256 "$prereg" --out "$scratch/asr"
cmp "$scratch/asr/transcripts.jsonl" "$c/asr/transcripts.jsonl"
"$py" -B "$c/run_models.py" qwen --release-sha256 "$release" --out "$scratch/qwen"
"$py" -B "$c/analyze_confirmation.py" --release-sha256 "$release" --run-dir "$scratch/qwen" --out "$scratch/fresh"
cmp "$c/analysis/tables.md" "$scratch/fresh/tables.md"
cmp "$c/analysis/transitions.tsv" "$scratch/fresh/transitions.tsv"
```
