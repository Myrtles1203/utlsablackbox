> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_reproduction/README.md`；源文件SHA-256：`c0e85801a0c09f77ca1701b917fede0cc0b0f2c275399663b5d96890797c8b00`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 最新完成状态（2026-12-01 汇总）

[总实验报告](../utlsa_acl2027/实验总览_20261201.md)覆盖方法设置、全部数据、案例、比较及 B/C。最新[A24三波结果](results/module_a_research/A24_progress_results_20261129.md)已闭合：放宽配置的 .05/.10 续跑及 .05 新初始化各有2/6 large-v3整句命中，仍为相同六对开发输入，无匹配的大幅度外部基线。累计28.51/30GPU·h，本阶段21.32/23，余总额1.49，预约全结清；A独立确认未运行。

此前[A23同GPU时间实验](results/module_a_research/public_benchmark/A23_FINAL_REPORT.md)的 .025 主终点为UTLSA0/6、RGE0/6、全帧1/6、CE0/6。现有结果尚未证明UTLSA相对成功率或成本优势。

以下为早期版本及历史记录；其中预算、运行状态和“当前”字样属于当时快照，以最新报告和budget.json为准。

---

# UTLSA 新实现与前瞻开发试验

本目录复现本地本科项目保存的 Whisper UTLSA 实现，使用新合成的普通英语陈述做真实生成和 Whisper-large-v3 解码。方法名称对应这份存量实现，尚未通过文献比较证明算法新颖性。

首轮已实际完成24个候选生成、32次large-v3转录。三方法两个种子分别均为0/4整句词元命中，严格原串同为0。辅助目标词错误率为base约0.741、UTLSA约0.593、全帧消融约0.481。这个探索性指标的差异不能替代整句命中优势。三种方法的整句率差均为0，小样本95%保守区间覆盖[-1,1]，对+10个百分点优势判证据不足。[开发全表](results/table.md) · [原始转录与指标](results/analysis.json)

dev-02/UTLSA/seed0发生一次外部SIGTERM中断，保存的部分日志时长至少6.158秒。续跑产生了最终候选，累计费用超过一次30秒上限。独立同预算比较对此pair/seed排除，seed0为3个配对、seed1为4个配对，四格皆为双方未命中。全dev表仍保留24候选。过程共享GPU，GPU1评分加载一次OOM后改用另一张RTX3090的GPU0，模型、FP32及解码设置一致。失败尝试尚未产生转录。[中断处理](results/analysis_note.md) · [独立复算](results/independent_verification.json)

干净源词元匹配4/4，干净目标3/4。最后一条目标语音的vase被读成forest，说明生成目标音频与指定文字的可识别性并不完全一致。该项按预登记保留，不能解释为算法失效的单一来源。四对都是dev，两个eSpeak设置不构成真实人声泛化。初始模型清单覆盖权重与JSON，但未提前封存tokenizer merges.txt；独立复核补记当前文件摘要，这项追溯局限如实保留。

编码器目标为有效帧内归一表征的余弦距离。三代理分别反向累加，使用同一次 Adam 更新并投影到扰动及音频幅度约束。目标帧数、Mel、损失倍率、随机初值及梯度过小放大规则与旧代码一致。新旧公式在 CPU 上使用同一冻结 base 编码器比较，Mel、损失、目标表征、输入梯度和分步累加的 Adam 轨迹差值均为零。GPU 两次独立反向的相对梯度差约 4e-5，完整日志留存。实现（原件未收录：`attack.py`） · [等价检查](results/verification.json)

新数据含4个源–目标对，2个合成语音设置，每对使用种子0和1。三种方法是base单代理、base/small/medium集合和集合全帧消融。每次生成给30秒上限和2500步上限，记录实际步数、模型前后向数、时间、扰动和SNR。只在完成生成并封存候选后加载large-v3。种子复跑不增加独立源–目标分母。[预登记](preregistration.md) · [配置](config.json) · [新语音清单](data/panel.json)

生成计时包括目标表征计算和优化，模型加载独立记账。时间预算是同设备上限，实际FLOPs不同。输入和模型在加载时核验SHA-256，生成阶段目标模型查询为零，评分时保留原始字符串及token ID。程序逐候选落盘并支持从完整候选续跑，失败日志也保留。运行过程共享GPU，墙时和停步数会受其他进程影响。相同种子和时间上限无法保证新一次运行得到逐字节相同波形。

复跑使用工作区已有 TriShardBench/.venv，torch 2.6.0、transformers 4.51.3，并在本目录 deps 内安装 torchaudio 2.6.0+cu124。没有修改原项目或原环境依赖。

    TriShardBench/.venv/bin/python -m pip install --no-deps --target utlsa_reproduction/deps torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
    TriShardBench/.venv/bin/python -B utlsa_reproduction/prepare.py
    HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TriShardBench/.venv/bin/python -B utlsa_reproduction/verify.py
    TriShardBench/.venv/bin/python -B utlsa_reproduction/run.py generate
    TriShardBench/.venv/bin/python -B utlsa_reproduction/results/score_on_available_gpu.py
    TriShardBench/.venv/bin/python -B utlsa_reproduction/analyze.py
    TriShardBench/.venv/bin/python -B utlsa_reproduction/results/independent_verify.py

已完成候选被校验后跳过，已完成评分按ID复用。要重新生成，应先把本目录作为完整归档保留，再在新副本清空 results 后运行上述流程。生成后改变代码、数据或配置将拒绝继续原run。本轮为dev探索，主指标与差值区间按预登记记录，四个开发对不足以支持一般化优势。
