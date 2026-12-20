# VCTK100 六条件消融与补充统计

[项目首页](../../README.md) · [论文架构](../../docs/paper_structure.md) · [六条件报告](ablation/main_results.md) · [主表 CSV](ablation/main_results.csv) · [配对统计](ablation/main_comparisons.csv) · [复算脚本](../../scripts/check_ablation.py)

本次归档包含 12 月 20 日完成的消融、九方法主实验的来源文件，以及此前未单列的敏感性与资源统计。**九方法和六条件共享 UTLSA 的 100 条候选及 400 条模型评分。** 在汇总样本数或成本时只计一次。

## 1　同学习率消融

以同一批 100 名源说话人的 100 条请求为单位，目标句固定为 10 个，每组 10 条。五个变体各生成 100 条候选，与历史 UTLSA 参照合并，四个识别模型共 2,400 条记录。学习率统一为 0.003，每条生成预算为 1,500 GPU 秒，沿用相同的初始化、扰动上限及候选选择规则。生成时段、物理卡和实际更新次数存在差异。

| 条件 | large-v3 命中 | 三代理联合命中 | 平均目标 WER | 平均 SNR (dB) | 平均更新步数 |
|---|---:|---:|---:|---:|---:|
| UTLSA（复用） | 83/100 | 39/100 | 0.0685 | 2.231 | 2,829 |
| CE-sum | 4/100 | 98/100 | 1.0362 | 2.694 | 2,454 |
| Full-frame | 76/100 | 41/100 | 0.0954 | 2.247 | 2,876 |
| Base-only | 50/100 | 20/100 | 0.4094 | 1.881 | 37,888 |
| Small-only | 64/100 | 10/100 | 0.2084 | 2.002 | 11,984 |
| Medium-only | 74/100 | 17/100，另 1 未知 | 0.1921 | 2.244 | 4,106 |

单代理条件只在生成时使用指定代理。评分时仍使用全部四个模型，所以三代理联合命中列与其他行定义相同。对每条目标词元序列算编辑距离并除以其长度，再对请求取平均得到表中 WER。原始文本完全匹配、去首尾空白匹配和语料级 WER 另见模型明细。

## 2　三个主要问题

![六条件配对差值。校正区间为 H1 68 至 89，H2 0 至 15，H3 12.67 至 28.33 个百分点](ablation/paired_intervals.svg)

| UTLSA 减对照 | 差值（百分点） | 描述性 95% 区间 | 三项比较校正区间 | 按目标领先 / 持平 / 落后 |
|---|---:|---:|---:|---:|
| H1　CE-sum | +79.00 | [70, 87] | [68, 89] | 9 / 0 / 1 |
| H2　Full-frame | +7.00 | [1, 14] | [0, 15] | 5 / 4 / 1 |
| H3　三种单代理的请求内均值 | +20.33 | [14, 27] | [12.67, 28.33] | 9 / 0 / 1 |

- **H1 的差距在留出模型上最明显。** CE-sum 在三个代理上同时命中 98 条，其中 94 条在 large-v3 上未命中。UTLSA 使用目标录音表征，CE 使用目标文字，差值描述两套配置。不能据此排除监督信息和校准差异。
- **H2 的改进仍有不确定性。** 两者共同命中 74 条，仅 UTLSA 命中 9 条，仅全帧命中 2 条，均未中 15 条。校正区间包含零，无法确认差距超过 10 个百分点。逐次去掉一个目标组后，差值在 +4.44 至 +8.89 之间。
- **H3 比较的是单代理平均表现。** 每条请求先求三种单代理命中指示值的平均，再配对相减。平均命中率为 62.67%。相对 Base-only、Small-only、Medium-only 分别多命中 33、19、9 条，这三项为辅助比较。H3 四格表允许出现分数。

区间按源说话人排序并配对重采样 50,000 次，NumPy 默认随机数生成器，种子 20261216。三项主比较各使用约 98.33% 的双侧百分位区间。对应同一批说话人和固定目标，不能据此推断更换模型家族、随机种子或目标句后的表现。

**未知项。** 600 条 large-v3 评分全部明确。Medium-only 的 `vctk-060` 在 base 上疑似截断，另两个代理命中，联合结果未知。Base-only 的 `vctk-026` 在 small 上疑似截断，另有明确未命中的代理，联合判定为未命中。所有请求保留在分母中。

## 3　复算数据与来源

| 文件 | 包含内容 |
|---|---|
| [主表](ablation/main_results.csv) · [原始统计报告](ablation/main_results.md) · [完整汇总 JSON](ablation/main_summary.json) | 六条件命中、词错误率、时间、更新次数、质量和对照统计。 |
| [逐条判定](ablation/main_per_pair.csv) · [候选指标](ablation/candidate_metrics.csv) | 2,400 个条件、请求和模型组合，600 个条件与请求组合。通过 `pair_id` 和 `method` 连接。候选 SHA-256 核对波形身份，`speaker_order` 保存重采样顺序。 |
| [四模型明细](ablation/main_model_metrics.csv) · [代理联合四格](ablation/main_proxy_joint.csv) | 24 组模型读出和 6 组代理诊断。其中 left 为三代理联合命中，right 为 large-v3 命中。 |
| [配对比较](ablation/main_comparisons.csv) · [分目标差值](ablation/comparisons_by_target.csv) · [逐次剔除目标](ablation/leave_one_target_out.csv) | 三项主比较和三项辅助比较，后两个文件将每组比较中的十条分组记录展开为各 60 行。 |
| [各目标命中](ablation/target_groups.csv) · [时长关系](ablation/duration_groups.csv) | 每个目标组及两种时长关系下的命中数。第 06 组仍在主表内。 |
| [费用分解](ablation/resource_summary.csv) · [作业明细](ablation/job_costs.csv) | 27 个作业累计 208.151214 GPU·h，含技术验证、失败、主动停机和四卡共享评分。中断作业中可以有已完成候选。计时为进程所用墙钟时间之和。 |
| [正式核验](ablation/audit.json) · [控制条件](ablation/controls.json) · [来源与原始摘要](ablation/provenance.json) | 正式结果及输入输出摘要。原始文件摘要与发布文件摘要分别记录，后者见仓库根目录清单。 |
| [技术验证](ablation/smoke_audit.json) · [技术验证配置](ablation/smoke_controls.json) | 4 名独立技术验证说话人、24 个候选、96 个评分位置及批量容量检查。均不进入正式表。 |

`generation_seconds` 是每条分摊时间，`checkpoint_seconds`、`batch_limit_seconds` 和 `batch_charged_seconds` 是整批时间，不能按候选行直接相加。参照组保留其历史时间，未再次计入本轮作业费用。候选表使用封存时重新计算的波形统计，UTLSA 的 SNR 与九方法记录可能存在浮点末位差异，候选摘要和四模型判定一致。

## 4　已发布主实验的补充材料

[九方法主报告](../2026-12-19/README.md)沿用统一检查点口径。九方法与消融中的 CE-sum、Full-frame 学习率分别为 0.0015 和 0.003，对应命中数分别为 3、80 与 4、76。两张表使用各自的候选，不相互替换。

[主实验来源目录](main_source/)按字节保留 [ModelScope 归档](https://www.modelscope.cn/datasets/myrtles/utlsablackbox/tree/master/experiments/vctk100_20261219) 的 12 个统计文件，原版本与文件摘要见[来源清单](../2026-12-19/provenance.json)。原导出中同时出现的历史计时字段供追溯，同一条请求只计一次。

- [原报告](main_source/main_results.md) · [原表](main_source/main_results.csv) · [原汇总](main_source/main_summary.json) · [原配对表](main_source/main_comparisons.csv)
- [候选统计与批量](main_source/candidate_metrics.csv) · [逐条来源](main_source/main_provenance.csv) · [模型读出](main_source/method_model.csv) · [联合命中](main_source/joint_proxy.csv)
- [新增六法核验](main_source/audit.json) · [九法来源摘要](main_source/main_audit.json) · [评分分配](main_source/scoring_run.json) · [61 项扩展任务账本](main_source/ledger.json)

九方法累计 375.956715 GPU·h，包含既有三法和补评的 125.122078 GPU·h，以及扩展部分 250.834636 GPU·h。原三法与补评费用已经纳入该数值，不能再加一次。

## 5　历史统计补齐

| 范围 | 文件和解读 |
|---|---|
| LibriSpeech 第二轮敏感性 | [44 行逐组剔除](historical/librispeech_leave_one_out.csv) · [汇总与输入摘要](historical/librispeech_sensitivity.json)。UTLSA 相对 ZQ 的差值在逐一去掉目标后为 +45.56 至 +56.67 个百分点，逐一去掉说话人后为 +47.42 至 +52.04。 |
| 历史配置复算 | [16 行方法表](historical/all_methods.csv) · [9 组配对](historical/paired.csv) · [复算来源](historical/audit.json)。仅反映六条件实验前的已有配置。LibriSpeech 第二轮的差值仍为 +49，原版 10,000 次重采样和本次历史复算的 50,000 次重采样采用不同种子及实现，区间端点有小幅差异。 |
| VCTK 原三法 | [历史按卡分组](historical/vctk_by_gpu.csv) · [原运行账本](historical/vctk_original_costs.json) · [补评成本](historical/vctk_supplement_costs.json) · [独立技术验证成本](historical/vctk_smoke_costs.json)。按卡表保留当时的计时标记。 |
| 只读引文重放 | [五张卡利用率](historical/replay_gpu_utilization.csv) · [费用](historical/replay_accounting.json) · [先前发布的 600 条决策与统计](../2026-12-15/README.md)。 |
| 既有结果 | [LibriSpeech 三轮](../README.md) · [历史 VCTK、质量与重放](../2026-12-15/README.md) · [早期负结果](../../docs/earlier_evidence.md) · [早期归档固定版](https://github.com/Myrtles1203/utlsablackbox/tree/2ad0193522fc7b4c247a0000adbe438604ab6f1e/archive)。 |

## 6　离线复核

从仓库根目录运行。标准库模式从公开判定、编辑数和候选数值重算汇总。安装 NumPy 后可复算区间。音频生成和语音识别不在复核范围内。

```bash
python3 -B scripts/check_ablation.py
python3 -B scripts/check_ablation.py --bootstrap
python3 -B scripts/check_supplements.py
```

公开的消融逐条记录去掉原始转录、参考句和说话人编号。保留派生判定、编辑数和重采样顺序。数据使用与署名见 [VCTK 语料说明](../2026-12-19/README.md) 和 [LibriSpeech 归档](../README.md)。
