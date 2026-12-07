> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/results_a18.md`；源文件SHA-256：`559dc63f54eeb684e11de9bb416cd29d1adf132a4c228959c58e03561cc39819`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A18公共开发结果（已独立复核）

六个LibriSpeech dev-clean源–目标对、六位说话人，seed0、单次尝试、ε=0.025，每方法300秒，受测模型为冻结Whisper large-v3。先完成全部生成和封存，再统一评分。

| 方法 | base命中 | small命中 | medium命中 | large-v3主命中 |
|---|---:|---:|---:|---:|
| UTLSA有效目标前缀特征损失 | 1/6 | 1/6 | 3/6 | 0/6 |
| RGE共享Whisper适配 | 0/6 | 0/6 | 0/6 | 0/6 |
| DGWE共享Whisper适配 | 0/6 | 0/6 | 0/6 | 0/6 |

UTLSA与RGE的配对四格：双方命中0、仅UTLSA0、仅RGE0、双方未命中6；观测差0个百分点。100秒和200秒端点的三法large-v3命中也均为0/6。264个计划读出全部完整，无缺失或截断。这里的差值界[0,0]仅表示本面板无缺失时的观测差，不是总体置信区间。独立单位为六个对，不能把18轨迹、54端点或264读出当成独立样本。

两条UTLSA长音频的large-v3输出包含完整目标前缀，但之后仍有18–23个额外词，按整句规则全部失败。两条干净目标录音在四个模型均未完整匹配；这些请求仍保留。代理完整转录与迁移、目标录音可读性、完整目标前缀之后的额外输出，以及源–目标时长与损失位置范围的关系仍待解释。编码器仍处理完整音频，损失位置遮罩不表示音频后段没有梯度；当前数据不单独识别这些条件的因果作用。

RGE/DGWE连代理目标都未达到，当前结果不能用来证明优于原作者系统。它们是共享Whisper及本地损失/更新的明确适配，不是原系统复现。UTLSA的300秒候选完成441–530步，RGE完成76–92步、DGWE完成74–91步；每次RGE/DGWE更新计算15个梯度，不能据步数直接称其计算更少。

所有候选满足登记L∞容差；全部54端点SNR约4.00–15.65 dB，不宣称不可察觉。按相同成功水平衡量的成本优势不可估，因为受测模型均未整句命中。

| 闭合作业 | 实测秒 | 保守GPU·h |
|---|---:|---:|
| 三方法两步短校验及15次代理读出 | 45.293748 | 0.02 |
| 正式生成block0，九条轨迹 | 2658.138067 | 0.74 |
| 正式生成block1，九条轨迹 | 2655.840733 | 0.74 |
| 全部264次正式读出 | 154.242592 | 0.05 |
| 合计 | 5513.515140 | 1.55 |

实测1.531532 GPU·h，保守账1.55h；CPU user3486.573058秒、system34.072827秒，另列不加为GPU。全部模型加载、保存及查询在唯一作业时钟内计入，不重复加嵌套耗时。生成期间受测查询为0，最终受测读出66次；这不等于没有代理计算成本或开发反馈。

判读：本公共开发面板没有显示整句迁移优势；总体相对优势仍为证据不足。按事前调度规则不启动新test-clean确认、不触发seed1候选复跑。下一轮执行已在评分前封存的同初值CE/full-frame消融，以检验损失方案和覆盖范围。所有原始失败与旧结果保留。

## 原始证据与复算

- [完整主结果及逐条转录](runner/stages/dev-v1/analysis_v1/results.md)
- [成本、端点、干净控制与代理/受测四格](diagnostics/formal-v1/report.md)
- 原始token与转录（原件未收录：`runner/stages/dev-v1/scoring/attempts/score-001/rows.jsonl`）
- [独立原始评分复核](independent_final_scoring_review.json)
- [事前开发协议](protocol.md)

在public_benchmark目录，用项目Python执行以下CPU入口；输出目录必须为未使用的新目录，不覆盖旧结果：

```bash
python -B analysis/analyze_dev.py --manifest data/manifest.json --canonical runner/stages/dev-v1/scoring/recovery-003.json --out runner/stages/dev-v1/analysis_recompute
python -B diagnostics/report.py --stage runner/stages/dev-v1 --canonical runner/stages/dev-v1/scoring/recovery-003.json --out diagnostics/recompute
```

GPU生成与读出确切参数分别保存在actual_block0_launch.json、runner/operational/block1_launch_20261128.json、actual_score_launch.json；[执行器](runner/README.md)说明如何新建stage复跑。已有冻结stage不得重复生成或覆盖。
