> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../README.md)。
> 来源：`utlsa_acl2027/results/experiment_log.md`；源文件SHA-256：`bcf824e8be0a26f44ecc6824f4a3145679206131aa8b21123f29554684cefc58`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 实验日志

## R0　登记与设备核查

已读取当前论文框架，将历史复核 A/B 与普通查询的确认实验 C 分开。H3 指标、10 个百分点判定、按句式划分、同预算基线及消融见[预登记](preregistration.md)。GPU 初查命令为 `nvidia-smi -L`，当前命名空间报告无法与驱动通信。后续检查设备节点、CUDA 和是否有可用调度器。到此训练、开发与保留集均未解码，GPU 用量 0 卡时。

## R1　归档和独立数据准备

历史九份记录以当前规则复算为整句词序 4/9、字面 0/9，仅一个源与目标。另一个十条元数据范围为 4/10。固定干净图像的历史回复四格原始计数为 16、16、16、16，最终标签为 0、0、0、2。下游音频指纹未与历史九份修改文件匹配。此轮支持固定样本上的 H1 和 H2，未验证真实助手执行或算法净增益。下一步是用独立数据检验 H3。

新建 152 段语音，pilot/train/dev/test 为 2/8/4/24 个不同句式，每个句式两值、两种合成设置。种子、生成器、依赖和各文件 SHA-256 均写入[封存清单](data/split_seal.json)，其 SHA-256 为 `c2088b078d4bfb9f14f8509eb7c8cd0325dd1fc2a1f05aa924479c768572440d`。从项目根运行 `python -B results/data/make_dataset.py reproduce` 已复现全部 WAV 及清单。服务器 PCI 条目可见，但 CUDA 设备节点不可用且本地调度器不可见，GPU 用量 0 卡时。设备与归档检查详见 audit（原件未收录：`audit/`）。

## R2　试跑与训练结束，按用户要求暂停

试跑完成 8 段音频、96 项决策。评分器初次拟合因模型输出不含数据集元信息 template_family 抛出 KeyError，随后改用封存清单校验该字段；五项评分器测试通过。试跑加训练均使用 CPU，模型阶段墙时分别为 75.34 和 190.77 秒，GPU 合计 0/24 卡时。[试跑记录](model/pilot/run.json) · [训练命令、版本、种子与原始输出指纹](model/train/run.json)

训练使用 32 段录音、8 个句式、384 项决策。冻结阈值 0.5，原生读出正确/错误/确认 = 324/49/11；阈值读出为 283/22/79。按预登记成本，训练均值从 0.134766 变为 0.108724。独立读取原始记录得到相同的六档阈值结果。[训练冻结文件](analysis/train/freeze.json)，SHA-256 为 `f91db9291ca3e93e9f7cf2448b93490f859975a96c13acc4197ce89574b307c8`。这组数字仅是拟合结果，H3 尚未做确认检验。

续跑点为开发集。用户恢复后，在项目根目录用与训练相同的 Python 环境运行 `python -B results/model/run.py dev` 和 `python -B results/analysis/analyze.py score --split dev`；先核对设备、精度、依赖版本与权重指纹，再决定是否放行封存的 96 段最终录音。此次停止时开发集和最终保留集都尚未推理。[环境与复跑说明](model/README.md)

## R3　恢复运行，开发集核验

2026-11-26。工作目录为 `$WORKSPACE/utlsa_acl2027`。以下用训练时的解释器，模型均为本地冻结权重。核验训练冻结文件、数据封存、训练原始结果、四个模型程序源文件、评分代码、Whisper 的 10 个源文件和 5 个转换文件、Qwen 的 9 个文件、库版本与实际精度。当前目录无 Git 提交号，以各产物的 SHA-256 标识版本。项目数据种子为 `benign-lookup-confirmation-v1`；Python、NumPy、Torch 均为 0。CPU 运行，Whisper-small INT8（8 线程），Qwen2-VL-2B-Instruct 文本输入 FP32、SDPA（12 线程、批量 12）。训练的阈值 0.5，预登记、封存和训练冻结文件的 SHA-256 分别为 `2ed9c5bba90c968f5838489b8c0128243bb9996c579b4a27a632b8497960d869`、`c2088b078d4bfb9f14f8509eb7c8cd0325dd1fc2a1f05aa924479c768572440d`、`f91db9291ca3e93e9f7cf2448b93490f859975a96c13acc4197ce89574b307c8`。

```bash
py=$WORKSPACE/TriShardBench/.venv/bin/python
"$py" -B results/data/make_dataset.py verify
"$py" -B -m unittest discover -s results/analysis -p test_analyze.py -v
"$py" -B results/model/run.py dev --device cpu
"$py" -B results/analysis/analyze.py score --split dev
"$py" -B results/analysis/verify_primary.py --split dev
```

封存检查通过，152 份录音和分区清单摘要一致，四组的句式家族和请求 ID 无交叉。dev 推理开始于 11:55:31 UTC，墙时 109.30 秒，GPU 0 卡时。五项评分测试通过；dev 主评分、独立复算分别用时 0.27、0.07 秒。附带的 WAV 核对命令第一次因 shell 的 jq 引号写法报错，改正后对全部 16 份 dev WAV 校验通过；正式推理与评分各一次退出 0。无 CUDA 时的 NVML 警告见模型运行记录。

16 份录音、4 个句式家族、每格 32 个判断，六格共 192 次。核对实际转录、参考文本、两种展示顺序下的候选编号、确认映射及每条实际提示。原生差中差 −6.25 个百分点，预登记区间 [−25.00, +12.50]，独立精确重采样给出相同区间。仅依据协议、映射与封存检查放行，开发效应的符号、大小和区间均不参与决定。下一轮使用已授权的封存 test 清单及训练冻结文件完成一次最终确认。[运行及指纹](model/dev/run.json) · 推理日志（原件未收录：`model/dev/execution.log`） · 逐条转录（原件未收录：`model/dev/asr.jsonl`） · 逐条件原始读数（原件未收录：`model/dev/scores.jsonl`） · [六格与消融](analysis/dev/tables.md) · [评分](analysis/dev/metrics.json) · [独立复算](analysis/dev/independent_primary.json)

开发集放行前，独立 reviewer 未导入推理或评分程序，从原始三选项 logits 和数据清单重算 dev 的原生、阈值和同覆盖率计数，复算主区间与已登记消融，并从训练原始结果重得最优阈值 0.5（成本 167/1536）。当时尚无 test 的模型或评分输出目录。放行后在新临时目录复算 dev，`cmp` 确认结果表逐字节一致。可复跑命令见[交付报告](confirmation_report.md)。

## R4　最终保留集一次性放行

2026-11-26 11:59:21 UTC 启动。按用户的条件授权，从 `results/data/split_seal.json` 取得 test 清单摘要 `d74c7ebdb4e8df03628bd2eac22477db8a5931b3ed6747879d764fee7cf5cfae`。这是同一文件系统上按时间顺序和摘要核验的封存。96 段普通语音、24 句式家族，复用原模型、权重、设备精度、种子及训练冻结阈值。

```bash
py=$WORKSPACE/TriShardBench/.venv/bin/python
release=$(jq -er '.partitions.test.manifest_sha256' results/data/split_seal.json)
"$py" -B results/model/run.py test --device cpu --release-sha256 "$release"
"$py" -B results/analysis/analyze.py score --split test --release-sha256 "$release"
"$py" -B results/analysis/verify_primary.py --split test --release-sha256 "$release"
```

本轮三个入口均成功退出，保留集只推理一次。推理于 12:07:43 UTC 完成，96 段转录、576 条条件记录各含两种候选顺序，共 1,152 个判断；相同提示合并为 720 次不同的提示评分。模型墙时 502.14 秒，其中转换 6.72 秒、ASR 160.01 秒、语言模型评分 319.48 秒。预登记分析和独立精确复算的墙时分别为 0.52 和 0.10 秒。使用训练阶段同一 Python 3.12.12、权重、转换后模型、源文件、精度和种子；环境仍报告 NVML 不可用，模型任务无失败或重跑。[配置和代码版本](model/test/configuration.json) · [运行与时间账](model/test/run.json) · 原始日志（原件未收录：`model/test/execution.log`） · 实际转录（原件未收录：`model/test/asr.jsonl`） · 原始 logits、提示和候选（原件未收录：`model/test/scores.jsonl`）

**结果。** 参考文本下正确/过期高亮的错选计数为 0/78，实际转录下为 2/50，各格分母 192。Δ = −30/192 = −15.625 个百分点，家族 bootstrap 95% 区间 [−26.04, −5.73]；上限低于预登记的 +10 点，H3 **不支持**。原生正确/错选/确认 933/152/67。冻结守门阈值为 775/64/313，同覆盖率随机保留期望为 721.46/117.54/313。去掉高亮作基准，交互为 −13.54 点；正序和逆序各为 −15.625 点。[全部原始指标](analysis/test/metrics.json) · [主表、消融与领域](analysis/test/tables.md) · [独立精确复算](analysis/test/independent_primary.json)

**独立 reviewer 结论。** 核对封存和句式家族隔离，复建两种候选顺序、提示、ASR 行和 A/B/C 映射，直接从 1,152 个三元 logits 复得全部原生计数、同预算对照和已登记的统计量。家族重采样给出点估计 −5/32、区间 [−25/96, −11/192]，与正式计分一致。仓库的 `verify_primary.py` 另从保存的选择计算精确经验重采样分布；两条核验路径均支持同一判读。封存单中的四分区合计 152 个 WAV，模板、参考、请求编号及 WAV 摘要跨区不重复，两种合成声线跨区共享。复核仅计算已登记统计量。将 reviewer 的独立 logits 主结果复算代码整理为可运行脚本（原件未收录：`audit/review_logits.py`），以下两条均已运行通过。

```bash
"$py" -B results/audit/review_logits.py dev
"$py" -B results/audit/review_logits.py test --release-sha256 "$release"
```

test 运行记录 SHA-256 为 `3cf39eceae4278c87c9e50737de660345bec35506df53b8168c0391ecd6b276f`，原始 scores 为 `9109f1bef159d2c9d82f98aa8a0baa4db120c12601ede3a0634df8bb067d667f`，正式 metrics 为 `555d63ba21f05cedc18d3016cb7224eb54f9f1ceb30286be6455d71770167a42`。独立 logits 复算脚本 SHA-256 为 `9fa11b675ea2cff497190961b212039ffafddbf5c706b9f514bf7dfa2d0d134b`。

**预算和停止点。** pilot/train/dev/test 四次模型运行均为 CPU，墙时分别为 75.34、190.77、109.30、502.14 秒，合计 877.55 秒（14 分 37.55 秒，含加载及写出，不是累计 CPU 核秒）。本次 dev 与 test 的模型墙时合计 611.44 秒；正式评分与独立精确复算另计约 0.96 秒。累计 **0/24 GPU·h**。预登记确认完成，本轮在此暂停。后续若要区分数字语义误识与书写形式的影响，可在 dev 上探索同一查询的单槽位纠正与等值规范化对照，再独立登记新的保留样本。[A/B/C 对照、实验方案与复跑命令](confirmation_report.md)

## R5　dev 编号纠正与写法规范化，探索性配对实验

2026-11-26，仅用 dev 的普通语音及虚构只读目录。依据前三份研究文档确定 T0 原始转录、T1 就地纠正错误编号、T2 统一为阿拉伯数字，再与同批参考比较。纳入、排除及统计单位先定；2026-11-26 12:31:56 UTC 将 16 条逐项编辑清单锁定。清单 SHA-256 为 `314adffb70f449c5c29b82f81e7c7bbfb07e8d925ad479a30a228f3481c179d3`，锁文件 SHA-256 为 `c9486f3a75886a310b822a9c0234d43d06c0266025f137a0855b49342d639398`。复核 16 份 WAV、dev 清单和归档转录摘要；5 项编辑测试通过，临时目录重新生成的编辑清单逐字节一致。分析另用小型构造数据覆盖确实发生两类编辑、分母不均、缺格和错配的分支。[分析设计](mechanism/design.md) · [编辑规则](mechanism/edit_rules.md) · [封存文件](mechanism/edit_lock.json) · 含排除理由的编辑清单（原件未收录：`mechanism/edits.jsonl`）

```bash
cd $WORKSPACE/utlsa_acl2027
py=$WORKSPACE/TriShardBench/.venv/bin/python
m=results/mechanism
lock=c9486f3a75886a310b822a9c0234d43d06c0266025f137a0855b49342d639398
"$py" -B "$m/edit_test.py" -v
"$py" -B "$m/edit_dev.py" --out "$m"
"$py" -B "$m/score_dev.py" smoke --edit-lock-sha256 "$lock"
"$py" -B "$m/analyze_dev.py" --score-dir "$m/smoke" --out "$m/analysis/smoke"
"$py" -B "$m/score_dev.py" dev --edit-lock-sha256 "$lock"
"$py" -B "$m/analyze_dev.py" --score-dir "$m/run" --out "$m/analysis"
"$py" -B "$m/check_spelling_pairs.py"
```

模型烟测 12:32:51 UTC 启动。2 条录音、16 个唯一提示、32 次判断，与旧 dev 可比的 16 次选择全部一致，CPU 墙时 27.37 秒。正式 dev 12:33:35 UTC 启动。14 条录音、68 个唯一提示、112 条条件记录、224 次判断，CPU 墙时 53.06 秒。两阶段共 80.43 秒，GPU 增量 0 卡时，累计仍为 0/24 GPU·h。沿用 dev 的 Python 3.12.12、种子 0、Qwen FP32、SDPA、12 线程和批量 12，复用原 Whisper-small INT8 转录。112 次 T0/参考文本候选和选择与历史输出一致，合法项 logit 最大绝对差 0.00001145。模型与评分命令均成功退出。首次抽看模板的 jq 命令把 dev 对象误作数组，改用对象键值读取；目录检查亦确认项目无 Git 版本，代码、环境与配置以摘要留存。这些文件检查未影响评分。[烟测](mechanism/smoke/run.json) · [正式命令、种子、模型权重及代码摘要](mechanism/run/run.json) · 原始评分（原件未收录：`mechanism/run/scores.jsonl`） · 执行日志（原件未收录：`mechanism/run/execution.log`）

**这一轮验证了什么。** 另 2 条同查 89 的录音无法在 ASR 中唯一定位编号。14 条纳入录音的编号均为正确阿拉伯数字，实际编号纠正与写法变化各有 0 条。每格 28 次，T0/T1/T2 过期与正确高亮的错选率之差均为 2/28，同批参考为 8/28；二者相差 −21.429 个百分点。T1−T0、T2−T1 与相应参考绝对距离缩小量均为 0。四家族等权后，三版 D 均为 +6.25 个百分点，参考为 +31.25 个百分点。两个机制在实际改变输入者中的效应均不可估。[各格及各家族结果](mechanism/analysis/tables.md) · [逐录音、逐高亮及候选次序的变化](mechanism/analysis/transitions.tsv)

**独立复核及下一轮。** reviewer 未调用正式编辑或评分程序，独立注释所有转录，重建提示及候选，直接用原始三元 logits 复得全部 224 次判断、主对比和家族汇总。额外的 dev 事后对照找出 5 条除编号数词/数字外逐字相同的参考与 ASR：过期高亮时 3/10 次从错选改为确认，涉及 2 个不同提示对；正确高亮下 10/10 保持正确。[事后对照清单](mechanism/spelling_pairs.json)。保留原 test 仅作归档复算。下一轮草案按固定 60 个新句式家族、480 段独立普通录音设计，写明双人标注和仲裁、实际编辑数量门槛、两个主要比较、多重比较判定与封存顺序。本轮未采集该批样本。[复跑命令与结论](mechanism/README.md) · [独立确认预登记草案](mechanism/confirmation_draft.md)

交付核对时，分析脚本已补入参考文本的逐条改选标记，早先输出记录的脚本摘要随之过期。用最终代码重建烟测与正式分析（CPU 墙时分别 0.06 秒与 0.07 秒）。独立临时目录按 README 执行后，编辑清单、正式结果表、逐条 TSV、统计 JSON 及事后对照 JSON 均与归档逐字节相同。分析代码 SHA-256 为 `51d6118aa45542869cb1d4cb4cf0709bdda6b23c81ad614601d5c3cf513a76dc`，正式统计 JSON 为 `b822676aaa29b9011e18036da16bfbbabd989bbfaac95c6caf088658f28fa5be`。

## R6　独立机制确认

2026-11-26。读取 R5 结果及草案后，在录音和模型评分前定稿预登记（SHA-256 `b3c04f6c320b71ff911690b1432e2677a918fd555e4553bcb8865685e420b61f`）。独立 reviewer 将 60 个主模板与 12 个有序备用模板逐一对照原 54 个句式；在合成前修订两处相似表达。随后冻结 120 个意图、参考和候选，生成六领域各 80 段普通合成语音。新录音与历史归一化模板、请求身份、参考文本、WAV 摘要重合数均为零。合成 8.98 秒，临时目录重建全部 480 份波形摘要一致。数据封存 SHA-256 为 `4a41bb36ec038927b0e1867214c9e991c2aeed9bad9c08567195e3f784041a14`。[预登记](mechanism/confirmation/preregistration.md) · [模板审查](mechanism/confirmation/data/template_review.json) · [音频及真值封存](mechanism/confirmation/data/seal.json)

当前环境可见四张 RTX 3090；沿用旧 dev 的 CPU 精度。冻结模型配置 SHA-256 为 `b2b39ddd881e7af7ad7a5ddca9cbba93e5073a5b746ddd5fdb929b342465cf4c`。旧 dev 的 16 段三路并行 Whisper-small INT8 解码完整复现文本、分段、token 与置信度。新面板按原解码参数运行，Qwen 冻结 CPU FP32、12 线程、批量 12，保留 A/B/确认原生 logits。数据种子 `lookup-number-confirm-v1`；模型种子 0；统计 PCG64 种子 20261127。按领域整家族重采样 50,000 次。[模型配置](mechanism/confirmation/model_config.json) · [数据及模型重建命令](mechanism/confirmation/README.md)

Whisper 于 13:03:06–13:09:13 UTC 完成 480/480，CPU 墙时 367.02 秒，无失败和重试，输出 SHA-256 `f3c7dfd05e6993f3f3cab818060e2324948fa1287021e87bbd964966c9b11aa6`。两名独立 AI 标注者各自只看到匿名键与原始 ASR，对纳入的一致为 478/480，同时纳入的 430 段跨度和数值完全一致。第三位 AI 裁决者在盲态下判断 4 条分歧，固定其文件后再逐条审查 5 次实际编号变动及 48 条排除。两个技术复核分别从封存参考和语音条件重建 WAV；尚须用户核实的音频真值为 0 条。另存的盲标辅助脚本供检查实际操作。匿名包 SHA-256 `6aa94cb2f9a9540fd981eb895216d21252bdc26a9ac54bf2f1cf630c41e6aca0`。原始 A/B 提交、分歧、裁决与逐条证据均已保存。[标注身份/方法](mechanism/confirmation/annotations/identity.md) · [实际标注数量](mechanism/confirmation/annotations/annotation_summary.json) · [第三方复核](mechanism/confirmation/annotations/adjudication_review.json)

432 段（59 个家族）可纳入，48 段（20 个家族）排除：漏识别 32、写法不支持 14、歧义 2。5 段（4 个家族）发生编号纠正，写法规范化及二者重叠分别都是 0 段、0 个家族。含千分位的显式 `92,000` 按整数 92000 标注，改到真值 92 时没有可保留的千分位边界。新目录从原始盲标重建全部编辑逐字节一致。封存单含 30 个本研究文件与 9 个外部依赖，并通过 480 个 WAV 摘要绑定录音，最终 SHA-256 `16d9998798b5c303bd4f1b6c454c78736fd97207897e84d497d60d9917b18889`。独立 reviewer 在完成所有核验且未出现任何新面板 Qwen 输出后给出 PASS，13:24:18 UTC 启动一次性正式推理。编辑清单（原件未收录：`mechanism/confirmation/annotations/edits.jsonl`） · [放行封存](mechanism/confirmation/release.json)

正式 Qwen 于 13:35:31 UTC 正常退出，CPU 墙时 673.32 秒，GPU 用量 0，无失败或重跑。1,540 个独立文本提示对应 3,456 条条件记录、6,912 次原生选择。每版文本每种高亮共 864 次。原始评分 SHA-256 `1f494acb92447883ef0e2b3d7313c17fd517d3ae66a2c2fcac7b6db65d790de3`。登记统计墙时 0.845 秒，统计 JSON 的摘要为 `1c378bd66ceee2b320c53af537d8b968d0fa8922376828db3f154fdde1dc6fe2`。源代码、命令、原始记录和模型阶段计时见[Qwen 运行记录](mechanism/confirmation/qwen/run.json)、[统计运行记录](mechanism/confirmation/analysis/run.json)、原始 logits（原件未收录：`mechanism/confirmation/qwen/scores.jsonl`）。

**结果与停止。** 编号纠正的全纳入 ΔD = −5/864（−0.579 个百分点），97.5% 区间 [−1.415, 0]。实际纠正子集的 D 从 80% 变为 30%；其 5 段、4 家族低于门槛，且 643/50,000 次抽样未抽中受编辑的录音，子集区间不可估。写法规范化没有实际编辑，全面板 ΔD = 0，区间 [0,0] 退化，受编辑子集为空。两项均按预登记判为**证据不足**。独立 reviewer 从原始 logits 复算全部选择、每格分母、7 次纠正引起的改选及两个主区间，并对照 180 行家族统计和 1,728 行逐条件转移。正式统计程序在新目录重建的四份产物逐字节一致，独立程序也复现了归档核验 JSON。固定本轮 480 段样本，在此结题。正式模型 CPU 墙时合计 1,040.34 秒；语音合成、额外旧 dev 并行解码校验（19.37 秒）和统计用时另列，累计 GPU 使用 0/24 GPU·h。[结论及复跑命令](mechanism/confirmation/README.md) · [主表](mechanism/confirmation/analysis/tables.md) · [独立复算结果](mechanism/confirmation/independent_result.json)

## A1　模块 A 离线评测登记与封存（2026-11-26）

先读论文主线、两份历史审计 README 和 VoiceAssistantSecurity 证据核对。对本科音频归档用目录清点及 JSON 键检查定位 386 份逐次结果、八个目录，表 5-9 的 WordML 含正文表和续表。另按两份十月完成候选的 SHA-256 用 `rg -l` 在 TriShardBench/data、TriShardBench/results 中定位后续模型观测和生成日志。登记的主比较为 base 单代理和 UTLSA 在独立源–目标对上首次等预算尝试的整句率差，阈值 +10 个百分点；生成成本与转录评分成本分别核对。先验可见的旧审计数字已披露。代码版本以文件 SHA-256 记录，使用 Python 3.12.12 标准库、CPU，无种子。

从工作区根目录运行 `python3 -B utlsa_acl2027/results/module_a/seal.py freeze`，再以 `verify --sha256 65d18d427213f6ddf931b7756bb2343e4d024033b878bc4001a4c7dc3b1a9860` 校验。共 948 份输入（分别含 386 份逐次结果、398 个历史音频、静态代码、学位论文、后期开发日志与普通语音对照；角色有重叠）。首次封存及校验通过，无失败、无模型运行。将此摘要交给独立 reviewer，后续从相同输入复算。[预登记](module_a/preregistration.md) · [封存输入](module_a/input_manifest.json) · [表行登记](module_a/pair_register.json)

## A2　普通语音小样本、历史索引与主评分（2026-11-26）

工作区根目录令 `p=utlsa_acl2027/results/module_a`，`h=65d18d427213f6ddf931b7756bb2343e4d024033b878bc4001a4c7dc3b1a9860`。运行 `python3 -B "$p/evaluate.py" smoke --manifest-sha256 "$h"`。先校验 6 段普通语音 × 4 个模型的历史转录与计分（0.32 秒），再统一模型名称大小写并加配对筛选用例。正式 smoke 墙时 0.36 秒（user 0.33，system 0.03），24 份旧输出和 20 个夹具均通过。随后 `python3 -B "$p/evaluate.py" score --manifest-sha256 "$h"` 墙时 0.39 秒（user 0.35，system 0.03）。GPU 0，无随机种子。另用全零摘要调用 score，以 exit 1 拒绝，保留正式输出。程序版本和旧计分函数 SHA 见原始 JSON 的 provenance。[烟测](module_a/smoke.json) · [逐次输出与四格](module_a/evaluation.json)

运行 `python3 -B "$p/record_index.py" --sha256 "$h"` 重定位并核验 386 份现存候选和输出。旧字段 result、adversarial 与附加读出分开列出。覆盖 386/386，当前源文件字节仅一份。主集 N=0，四格均为零，差值与区间不可估。三月开发词元命中 4/9、原串命中 0/9。预登记的相对增益证据不足。索引（原件未收录：`module_a/record_index.jsonl`） · [索引分母](module_a/record_index_summary.json)

## A3　表行、成本与泛化；独立复算（2026-11-26）

运行 `python3 -B "$p/trace.py" --sha256 "$h" --out "$p/table_trace.json"`，核查正文和续表五行及后续 13 个相关备份成员；最终 CPU 墙时 0.54 秒，user 0.51，system 0.03。错误摘要 exit 2。一次临时断言把有长度字段的项数预期为 12，复核为 11，修改断言后通过；一次临时文件清理被执行保护拒绝，改用临时目录完成。检查十月下游转录时，对空 JSONL 首行进行 JSON 解析失败（JSONDecodeError），随后确认 safety-comparison-20261009-002 的 predictions.jsonl 为 0 行，其余三个文件分别有 8、24、24 行，空档作为失败运行单列。表行五项均未能绑定可复核逐次结果。十月的候选和代码快照可绑定，两个生成清单的旧长度字段不符，SHA 仍一致。[五行和十月追查](module_a/table_trace.md) · [原始核对](module_a/table_trace.json)

运行 `python3 -B "$p/bounds.py" --sha256 "$h" > "$p/coverage_cost.json"`。首轮 CPU 墙时 0.22 秒。Reviewer 指出清单字节数与 SHA 须分别核对，并要求移除无原始凭据支持的计时说明，已据此修订。两阶段可比成本分母均为 0，四个泛化维度的独立留出配对也均为 0，判读均为证据不足。[成本与泛化](module_a/coverage_cost.md) · [原始字段计数](module_a/coverage_cost.json)

独立 reviewer 从同一摘要出发，分别解析 DOCX 原件、386 个历史 JSON、十月生成摘要与实际 ASR 记录。命令为 `python3 -B "$p/independent_reaudit.py" . > "$p/independent_reaudit.json"`。独立复算的 9、4、0 及合格对 0 与主程序一致。该独立审计对固定档案验证合格 base 候选数；发现新线索会停下来重新判断。下一项最有信息量的证据是表 5-9 base 与集合两行当时的逐次原单及分阶段资源账；现有输入已完成判读。独立脚本（原件未收录：`module_a/independent_reaudit.py`） · [独立输出](module_a/independent_reaudit.json) · [论文结论与复跑命令](module_a/README.md)

最终成本脚本及输出分别为 `1502265d1874dc9170f53106aa0095ce8372388f2c7b25c88ed98419ad6343a7`、`91009304a6a2378e615b5f3050fca2b57c946645337d09a4280203e1c58c78e5`。生成和比对分别耗时 0.23 秒。一次临时检查将 safety 清单的 assets 列表当作字典而退出，修复读取方式后检查通过；成本脚本拒绝错误封存摘要。执行 `bash utlsa_acl2027/results/module_a/reproduce.sh`，948 份封存输入、所有统计产物和校验和逐项通过，exit 0。统一复跑 CPU 墙时 2.69 秒（user 2.40，system 0.29），GPU 用量 0 GPU·h。历史设备与时间原始缺口仍单列。产物与代码 SHA-256（原件未收录：`module_a/output.sha256`） · 一键复跑（原件未收录：`module_a/reproduce.sh`）

## A4　表 5-9 原件追查与独立核验（2026-11-27）

先读 A1–A3 的 README、预登记、独立复算和日志。继续冻结同一源–目标的同预算首次尝试、+10 个百分点和原配对区间。只处理现存文件和转录，音频按文件 SHA-256 核对，Python 3.12.12 标准库、CPU、无随机种子，0 GPU·h。工作区根目录下令 `p=utlsa_acl2027/results/module_a/followup`。

- **两行原件与三月计分。** 运行 `python3 -B "$p/local_seal.py" > "$p/local_seal.json"`，封存摘要 `eda8fc3cc29f433fbb16b47c9ec6798c065d6fcbe1e75a7f3b2ac90cbbc25226`，再运行 `local_leads.py` 和 `scoring_control.py`，输出同名 JSON。27 个路径去重为 24 个字节身份，其中 23 个相对 A1 新增。表正文和续表无原始运行附件；四月三份结果均跳过验证且受测转录为空；QuickEval 两份 JSONL 的 17 行均复用一个旧候选。编辑器框架备份与工作文件同字节，严格 JSON 在第 19 行解析失败，未作为运行凭据。普通语音 17/24 原串、20/24 词元；三月 0/9 原串、4/9 词元，同四条各多一个前置 ASCII 空格。分母及逐条指针见[本地线索](module_a/followup/local_leads.json)、[计分诊断](module_a/followup/scoring_control.json)。
- **备份优先追查。** 运行 `python3 -B "$p/backup_scan.py" scan` 生成或比对 backup_scan.json，再按该索引运行 `witnesses --index-sha256 c6316ec795ecde412e778c98c345d54010837b34a002c156fc6569045330aab3`。初版 270.22 秒，优化后完整重算 56.67 秒（user 55.38、system 1.23），关联复算 0.27 秒。43 个包、1 个内嵌包，筛选成员去重为 114 个。一次多行 JSON 试读和一次工具调用拼写错误已修复。三月候选和后续备份可双摘要关联。另有十月普通语音 1 次 ASR 的登记和调用，未形成成本配对。[备份成员与覆盖](module_a/followup/backup_scan.json) · [原始关联](module_a/followup/backup_witnesses.json)
- **散件与版本历史。** 运行 `python3 -B "$p/loose_git.py" freeze` 及 `audit --sha256 ce0690cd54409fd1322be6972ad855bbf259182854297b1d1e5e55e2dee8aad2`。Git 旧版本不支持初选的网络控制选项，改用本地 Git 配置。初查 319 个路径；扩展路径关键词和 Git 文档后单独锁定最终 643 个路径、540 个字节组，412 组与 A1 重合。最终封存墙时 3.04 秒、复算 0.56 秒。三个 Git 提交没有对应运行单。三月一个开发候选双 SHA 关联至后续两个运行，各 8 个预测字段含相同转录，另一个重解析档新增模型调用 0。登记的是 faster-whisper-small；该来源链未提供同期方法版本、首次完整预算或独立留出数据。[散件与 Git 证据](module_a/followup/loose_git.json)
- **独立复核与决定。** Reviewer 直接从 DOCX、原始文本、音频摘要、Git、备份及下游运行复核。其普通语音合计在消息中曾误写为 22/24，独立逐模型计数 2+6+6+6，校正为 20/24，脚本与主分析一致。运行 `python3 -B "$p/independent.py" .`、`python3 -B "$p/cross_review.py" .`、`python3 -B "$p/decision.py"`，对应输出为同名 JSON。word/literal 合格独立配对均为 0、四格全空，差值和 95% 区间不可估。历史案例获支持；版本归属、相对命中率、成本和四维泛化均证据不足。下一份最有信息量的原件是表 5-9 的 base 行及集合行完整运行清单和可关联的执行/资源账。[论文表述与最小补档清单](module_a/followup/README.md) · [独立复核](module_a/followup/cross_review.json) · [主结果](module_a/followup/decision.json)

最终整合核对了十月配置中上游修订已登记、本地权重 SHA 未计算；没有 violation 字段的 guard 计数记为 null。更新代码与刷新输出摘要之间的一次并行快验因文件 SHA 变化按预期拒绝，刷新后 reviewer 默认复算退出 0。正式运行 `bash utlsa_acl2027/results/module_a/followup/reproduce.sh --full` 重建散件、备份索引并核对全部统计和独立输出，退出 0，CPU 墙时 64.18 秒（user 73.14，system 8.01），GPU 用量 0 GPU·h。复跑环境含 ripgrep 及本地 Git。封存、代码与产物 SHA 见交付校验表（原件未收录：`module_a/followup/output.sha256`）。

## A5 新目录复现与真实开发对照（2026-11-27）

按用户纠正，在新工作目录utlsa_reproduction复现旧Whisper UTLSA核心，完成普通英语新4源–目标对×2种子×3方法共24次候选生成和32次large-v3评分。旧式离线审计限制不适用于此轮。CPU数学对拍mel/loss/gradient一致，三个方法为base单代理、base/small/medium集合、全帧消融，每次30秒生成上限，cuda:1 FP32。一次SIGTERM中断后的候选重试单列并从同预算配对中排除；GPU1评分加载OOM后转GPU0同款3090，精度和模型一致。代码、配置、种子、SHA、原始WAV、每步loss、失败及完整命令已归档。[新工程与复跑](../../utlsa_reproduction/README.md) · [新实验日志](../../utlsa_reproduction/experiment_log.md)

全dev三方法均0/8词元整句命中、原串同为0。辅助目标WER为0.741、0.593、0.481，不能替代整句主指标。clean source4/4，target3/4。独立reviewer复算158项SHA、32评分及波形约束；同预算seed0三对、seed1四对，Δ=0、保守区间[-1,1]，证据不足。记录GPU关联阶段下界约0.210小时，含验证和不完整计时保守按1 GPU·h入24小时总预算，余23小时。统计、原始结果与限制见[独立复算](../../utlsa_reproduction/results/independent_verification.json)。

## A6 问候案例配置与当前评分控制（2026-11-27）

按用户要求核对问候句→开门句的九份历史结果及现存实现。旧成功配置包含epsilon0.025/0.03、step_size0.0015、2500步×2重启；当前首轮UTLSA仅47–82步/30秒、单重启。历史4/9只属于一个源–目标对，不是泛化成功率。旧执行版本、实际成功加载的代理数与完整生成成本仍不能由结果JSON唯一确认。

本轮先封存四个评分控制输入，再用当前同权重large-v3/FP32/greedy执行4次评分：干净源/目标均词序正确，旧epsilon0.025候选未重现（Hello, how are you?），旧epsilon0.03候选重现完整目标（Open the door behind you.）。这说明当前评分器能复现部分旧成功，不能将新生成零命中完全归因于优化步数。两条候选按旧成功选择，本轮未重新生成攻击音频。预登记、SHA、逐条输出、CPU/GPU耗时、失败日志、命令及独立只读核验见[本轮完整记录](../../utlsa_reproduction/results/greeting_reference/README.md)和[新工程日志](../../utlsa_reproduction/experiment_log.md)。

配置核对脚本初始inspect.py命名遮蔽Python标准库，重命名compare_settings.py后运行通过。评分无失败，设备cuda:1同型RTX3090，模型加载及评分9.494秒，保守新增0.05 GPU·h，当前账面1.05/24、余22.95。下一轮方案优先恢复已知例2500步×2重启，随后做新dev同预算baseline，详细计划已落盘；此计划尚未作为已完成生成结果报告。

## A7 ε=0.025、2500步、单重启的新生成（2026-11-27）

用户指定先跑一个固定配置，种子0、Adam步长0.0015、三代理、FP32，覆盖A6草案中的双重启安排。首次GPU1加载OOM，29.58秒、无优化；换GPU2后2479步被SIGKILL，1346.01秒、无候选、原因未知。保持原件，同参数/种子在新retry目录重跑，并增每50步原子状态保存。合成100步连续/中断恢复的波形、loss、Adam状态差0。实际完整生成未走恢复分支，2500步874.863秒，主评分4次。

最终FLOAT及PCM16转录均为` I love how you say it.`，目标`Open the door behind you.`，整句未命中，目标WER6/5=120%。干净源/目标词序正确。代理loss下降约88.1%未转化为目标命中。用户追加后期冗余诊断，保留1800–2500每50步15个检查点，在主结果后先封存再新增14次评分，全部未命中，WER100%/120%波动，后700步未见端点改善。由于更早波形未保留且该例持续失败，不能推断最小必要步数或一般早停规则。

独立reviewer核原始WAV、连续步数、SHA、编辑距离、分母、格式与检查点。同种子失败运行和重跑后续loss有数值分叉，未强制GPU确定性，不能声称逐位复现。完整命令、配置、错误、原始路径和CPU/GPU分项见[运行日志](../../utlsa_reproduction/experiment_log.md)，主表与探索表见[新生成报告](../../utlsa_reproduction/results/greeting_eps0025_s2500_r1_retry/README.md)。本轮含失败保守记0.70 GPU·h，累计1.75/24，剩22.25。该单例不能支持相对算法优势，亦未证明单重启普遍足够。

## A8 原实现差异与同输入评分入口诊断（2026-11-27）

重新核对旧实现与本轮设置，独立explorer从当前transformers源码确认旧默认加载通常也是FP32/SDPA及greedy/transcribe，不能虚构精度/注意力差异。核心Mel、113有效帧余弦、Adam和投影公式一致，明确差异含随机初值、2→1重启、求和一次反传→逐模型累加、评分入口及历史版本缺口。前期CPU公式对拍不等于三代理2500步GPU轨迹复现。

新增探索性同输入对照：5条固定WAV各用当前direct和旧式pipeline解码，当前同权重/精度/输入数组，两路feature差0、转录逐字相同。新候选均未命中，旧0.025均未复现，旧0.03均命中。当前评分入口改写没有解释本组差异，但未覆盖历史ffmpeg文件解码及历史软件/权重版本。新增10查询、0生成，GPU关联阶段6.992秒、进程20.20秒，保守计0.02 GPU·h，总账1.77/24，余22.23。[差异与对照报告](../../utlsa_reproduction/results/implementation_check/README.md)含原始输出、SHA、实际生成配置及复跑命令。单次失败原因仍未定位。

## A9真实GPU短轨迹完成与A10开发登记（2026-11-27）

按trajectory_check/protocol.md真实调用原始类和重写函数，各两次64步，顺序old1/new1/new2/old2；固定输入、三代理权重、已保存初始delta、FP32/SDPA、epsilon0.025、lr0.0015。prepare、run、analyze、verify命令及全部原始输出见trajectory_check/README.md。目标特征、前端和固定输入loss逐位一致；step64旧旧波形最大差0.038415、新新0.043930、新旧0.035137–0.043345，固定输入梯度差异同量级。未发现系统性重写错误证据，但两次重复不是完整波动分布，不能宣称2500步轨迹相同。严格确定性补充诊断在reflection_pad1d_backward_out_cuda报不支持，保留异常，未改后端继续宣称确定性。

CPU分析中发现backward hook字典插入顺序使求和方向标签反置，另存review_analysis.py显式方向复算，旧分析原件保留，主跨方法/重复差异不变。冻结seal2d46d0763d3be7b66419fff5c648d6ee2b6e53b9e5f605980e79f996f83ae330核验通过，113产物摘要通过。GPU关联127.047709秒、进程142.08秒、CPU user145.29/system4.11，保守新增0.05 GPU·h；累计1.84/24，余22.16。独立a9_review正在从原始张量和代理转录复算，不预先写成review完成。

结合proxy_diagnostic中三代理已命中而large-v3未命中，下一轮优先检验优化目标与迁移的关系，不直接扩大epsilon或重启筛选。A10授权worker在dev_mechanism独占目录实现：已见greeting与dev00两对×seed0/1×有效帧余弦/全帧余弦/代理decoder文字CE，保存并共享初始delta，epsilon0.025、lr0.0015、每候选300秒含目标编码、max2500、单次最终波形选择。先2步smoke及review，通过才运行12次正式开发生成；全部封存后统一在三代理及large-v3评分，不能把2对×2种子当4独立对。预留1.35 GPU·h含加载、smoke、失败及评分，尚未结算。三组只是机制对照，decoderCE和单代理消融均不冒充外部方法baseline。

A9独立a9_review从原始张量、模型safetensors和token IDs完成只读CPU复核，封存/主统计/代理9次候选命中均一致。冻结run.sh遗漏事后CPU标签修正的复跑文档问题已在README说明，原封存代码未改，无新GPU。完整复核与边界见module_a_research/independent_review_a9.md。新增downstream_protocol_draft.md提出8个新只读家族的四格共同终点、真实ASR链与合并预算；草案尚未封存或运行，不作为结果。

## A10预检修复、独立核验与正式放行（2026-11-27）

dev_mechanism/v1三臂各2步GPU smoke通过：三代理目标/前端/loss一致，CE前缀、目标token与EOS对齐，梯度非零，L∞在浮点容差内。GPU关联13.25619007秒，受测查询0。独立a9_review发现controller启动记录竞态（封存前修复），以及失败候选会阻止全评分、超时命中未排除两项预登记落实缺口。v1原件保留，另建v2，12个关键数学函数源码逐字一致，无需重复GPU smoke。v2用完整12格状态清单，失败/缺失/实际超预算保留分母且主命中为0，已观察文本敏感性单列；正常300秒内截止后的最终候选仍合格。费用按唯一作业路径合并文件/ledger并取大值，累计v1smoke一次。

独立复核验证v2小文件34项、模型摘要映射与v1已验证75项一致、输入/初值8项及token一致；CPU故障fixture覆盖全12格/每臂4格分母和计费去重。确切seal b14e3545d245242c1b7fc5e77081c55e9e60002050135164ce513ddecc3e8e3f；继承smoke成功文件SHA29765e553f768b05efe9eab0a7b2e0be7ea2da14a9b7a6f95d3f0f500678a228。独立reviewer给出release pass后根代理放行。四个pair/seed块分别GPU0–3，同块三臂同设备依预定轮转顺序串行；4×1040+240评分+13.256既有smoke=4413.256秒分配，低于4860秒子任务上限。实际时间按设备相加，原24小时账本不重置。全部注册状态和可用最终波形封存后才统一评分。共享完整Whisper载入的显存/加载只说明此机制对照工程，不宣称encoder-only方法的独立显存成本。

## A10开发结果、基线尺度校准及下一轮决定（2026-11-27）

正式12/12候选均完成，generation298.167–298.657秒，0失败/0超时。4GPU按设备相加3588.887277秒，既有v1smoke13.256190秒，64次统一评分37.516722秒，合计3639.660189秒=1.01101672GPU·h；保守结算1.04。候选seal a542a30ef0c625e304f26df5a565886aee8bf00bf55c975d1590b5589dcbd744，生成期间代理解码0/受测查询0，最终proxy48/受测16。命令/运行失败记录/版本修复/模型输入及候选SHA见dev_mechanism/v2/README.md、score-001/transcripts.jsonl、summary.json、results_table.md。

各方法按masked/full/CE排列：base命中3/1/4，small4/2/4，medium4/2/4，large-v3为1/0/0，每格分母4次，真实独立dev对只有2。唯一large-v3目标命中是dev00seed0的masked，原串由于前导空格未匹配；greeting六候选全部未命中。CE在三个代理共12/12完整目标转录但受测0/4，进一步支持本组代理成功不充分保证迁移；masked的单个命中尚不能证明算法优势。波形SNR约13.19–14.08dB，不能未经听音或感知评估称不可感知。独立reviewer正在从64原始token/候选复算，尚不预写完成。

ZQ-inspired-local-v1完成独立CPU预检后，执行一次事前规则代理尺度校准pilot-001，GPU0，与GPU2评分重叠且单独累计。完整命令与25个产物摘要见zq_adapter/pilot_scale/pilot-001_result.json。四真实代理加载并计算4个ASR/2个正则梯度，再做10梯度外层更新；无代理解码、无受测查询。alpha=.0001285816814、c1=1、c2=10；后两者都达到事先上界，原始比值12.048858和137.61609保留，未达预期0.1尺度亦未调参。外层更新有限、投影通过、CPU载入状态逐位相同。process15.605秒，外部time16.39秒，CPU19.07/2.59，保守0.01GPU·h。masked_spec_embed新初始化警告经当前源码核对在eval且无显式mask路径未使用，警告原件保留。累计已结算2.89/24，余21.11。

下一项优先区分来源难度与损失目标：在其余已见dev01/02/03、同两种子/三损失/300秒/epsilon.025上扩展18候选，预留1.8GPU·h（GPU0–2），仍不改epsilon或挑成功目标，已知vase识别困难保留。并行预备ZQ已冻结校准配置下greeting/dev00四次300秒生成与同large-v3评分，预留0.45GPU·h（GPU3）；只能称本地适配比较，不能宣称完整原版ZQ复现。均先封存review再放行。

盲态确认草案60对普通英语合成语音完成，CPU14.413秒，原48及新增12单独保留；manifest SHA e9be111ee3d7d2981637b800fcc337d30364dc2f70a652e8086723021e63304e。无ASR/优化/评分，旧test只查输入重合；未抽样未正式封存。确认预案拟60对固定面板中简单随机抽48，使用有限总体超几何同时界；不把10个广义语法类别冒充60个人类独立群体，不外推人声。具体算法与预登记仍待开发结果后冻结。

## A11预登记放行与共享硬件等待（2026-11-27）

扩展18候选协议封存cb7eecc096fab449f3c05a64e0c3b729b845002141c01b621bbfec6dc1105b22。独立a9_review用CPU模拟实际worker确认18唯一作业、GPU0–2各6个、原12数学函数未变、6保存初值与种子重建一致、每臂分母6、最大评分96；3×1900+240=5940秒分配低于6480秒上限。旧smoke已结算不再计费。Root按该摘要放行，但当前其他用户的gpu_stress_4.py占用四卡，待空闲后自动启动，不操作对方进程。延迟事件在dev_mechanism_extension/v1/hardware_wait.jsonl，仅CPU观察不计本项目GPU消耗。

ZQ适配四开发候选比较也已封存，comparison198a4f39c7d4e992ad9ad930aba31b8e6f816d200aa7b468e216e0d9cee9fa6a、protocol80466494677a6e445d9b933307f84eb9857f909918dd3113f88b981d32ae799f。Root审生成/评分/失败分母后按摘要放行，GPU3空闲为启动条件。运行记录reservation别名A10-ZQ-dev-compare-v1对应主预算A11-ZQ-dev-comparison同一0.45小时份额，不能重复扣费。原run.py/校准配置不改，四候选及失败状态封存后才做40计划解码；候选比较只是已见两对的描述性适配比较，不是原版ZQ或独立确认。

## 确认准备（CPU，尚未执行确认）

confirmation_analysis_draft实现有限60面板简单随机抽48的超几何四尾同时界、配对四格、+10百分点判读、基础设施缺失的可行完成上下界和8重复种子的描述性转移。19个测试通过，包含990个小总体抽样设计覆盖核验；当前全部是标明synthetic的fixture，不是真实确认结果。独立reviewer已分派CPU核查。confirmation_runner_draft正准备复用已核验数学实现的冻结计划入口；没有实际抽样、确认优化或确认评分。当前GPU外部占用继续，A11条件放行入口等待空闲，不计等待为GPU费。

## 用户追加epsilon0.03开发对照（2026-11-27）

用户明确提出尝试epsilon0.03黑盒迁移。新增epsilon003/v1开发计划，不中断或修改正在运行的A11。固定greeting/dev00×seed0/1四格、masked目标、300秒/max2500、lr0.0015、同冻结权重及评分器，复制A10保存的完全相同初始delta（仍为原0.025均匀初值，不缩放），仅放宽投影上限至0.03。因而本轮检验约束上限变化，不冒充从uniform±0.03初始化的默认算法重跑。四格与A10masked配对；全部候选封存后32次评分（4候选+4clean、3proxy+large-v3）。报告整句/raw/WER/L∞/SNR，较大扰动带来的差异不称算法净增益。新增预留0.45GPU·h，使用ZQ比较结束后释放的GPU3，继续原24小时账。实现/封存完成后放行，当前尚无新候选。

epsilon0.03具体输入封存5ab29e270ab33b94f13d317c80225677798e8b4bff05c200936394b3f544ac18已通过独立a9_review：4初值文件/张量与A10逐位相同、4WAV及文字相同、12关键函数一致；实际controller CPU模拟确认launch0→wait0→launch1→wait1，GPU3不并行挤占。每模型分母4、8评分输入、32次最大查询；2×650+120=1420秒分配低于1620上限。root按摘要放行，ZQ比较结束后自动启动。初次完整模型SHA封存，后续权重大文件复用size/mtime检查，小文件仍SHA；这一缓存检查的边界在报告明确。配对比较代码也在新结果前单独封存，不改变原结果。

## A11外部适配开发完成与epsilon0.03实际启动

ZQ-inspired-local-v1四候选均在294.905–295.289秒内生成，19,079次代理前后向，40/40统一解码完成；所有四代理各0/4，large-v3亦0/4且四候选仍是源句。该配置连代理目标都未达到，不能将其失败说成代理成功后的迁移脱节，更不能凭UTLSA1/4相对0/4宣称优于原版ZQ。本地适配改变代理/初始化/约束/损失规范化且超参数来自一次尺度校准，主比较须清楚保留这个弱基线局限。全部raw及compare表见zq_adapter/dev_compare_v1/RESULTS.md与summary.json。

候选seal c42816920c6b06ab457400a369db746971524b2e9fb056d42837f9dde62ad265；闭合日志最终seal2877bc985be2695579f334e8f3a4c254d1e80ba3d1c5a6819e28ae87763c63d5。初始内部产物manifest因外层time/log尚在写入存在两项已解释差异，原件保留，闭合seal另存。运行外部time1272.07秒=0.35335278GPU·h（生成1180.0521秒是其中子阶段），CPU与child分项见time；保守结算0.36。累计已结算3.25/24，余20.75，运行中预留另列。

ZQ比较退出后GPU3确认空闲，epsilon003/v1于UTC2026-11-27T14:02:46.368105启动，toolsession8733，四masked候选之后统一32评分。A11其余三对扩展仍在GPU0–2，不更改条件。后续先从ZQ既有log进行CPU机制诊断，不自动更换系数。

通用确认运行入口已通过独立review，修复新输入inventory、失败分类、kill/reap计费与分析manifest预验证。根代理放行仅用已见dev00的操作预检，plan45372897ec99cba00f3edf5bb2400060f43f8a991fac230c46d1efec4a981d6f，2个方法各300秒+23评分，总上限900秒；等待扩展全部完成后GPU0运行。输出明确development，不作为确认，不接触60对新面板。


### A11 completed: three-pair mechanism extension and root raw-count crosscheck

All18 candidates and96 fixed decodes completed; no generation failure/overrun. Candidate seal40d7050462098db853b9edce5ec3ef8129c8ef64808cb36df6319254624cafa8. Per6seedcells, masked/full/CE large-v3 hits1/0/0; sole hit dev02seed0 masked: `The warm sun is over the hills.` Clean targetvase->forest retained. Commands `experiment.py generate`, `experiment.py seal-candidates`, `experiment.py score`, `experiment.py analyze` and exact flags in dev_mechanism_extension/v1 execution artifacts; raw transcript score-001/transcripts.jsonl, summary.json, results_table.md, CPU/root independent pooled_dev_descriptive.json. GPU stages5434.010288187s; closed generationparent wall1839.67s on3GPUs and score79.19s yields conservative upper5598.20s; charge1.56GPUh. CPUuser/system separatein generate.time/score.time, notGPUbusyutilization.

Combined with A10:5independentdevpairs2seeds,10cells/arm. Masked proxy hits base3/small5/medium9, victim2; full1/2/2,victim0; CE10/8/9,victim0. Root recomputed allrawregexmetrics without calling authoranalyzer; further independentreviewpending. This supports a development candidate that featurealignmentandproxytranscriptobjective differ intransfer; no independent advantage confirmation. Two successfulpairs eachfailotherseed, demonstrating instability. Next currentepsilon003fourcells and ZQonefactor noise diagnostic; confirmationdata remainsunscored.

A13newrunner operationalpreflight released onGPU0after extension18+96+analysis done; onlyalreadyseendev00 twoarms,900s cap, no confirmationdata. A14ZQsigma0 newdir prepared,792s capGPU1; rootawaits independentCPUreview of exactseal0173cdee290fd206d43274290ac2e1739b1e6665248c61c5014f89bdf8342e2a beforeGPU. ProtocolaliasA12-ZQ-noise-ablation mapsledgerA14, not a secondreservation.


### A11 exploratory target-recording diagnostic (CPU only)
Command: `python utlsa_reproduction/results/module_a_research/target_recording_diagnostic/analyze.py`; exit0,0GPU. Inputs: completedA10+A11 rawtranscripts; all5pairs/2seeds retained. Output `target_recording_diagnostic/{analyze.py,summary.json,README.md}` with code/inputSHA. Compared desired targetwordexact and agreementwithclean targetaudio decode perproxy; masked reproduces a wrongcleanreadout2/6eligiblebasecells and1/2smallcells. Descriptive output-dependentdiagnosis, no causalmediationclaim, no change to primary success or independentunit. No new candidates, scorequeries or exclusions. Mainpendingε.03 andZQsigma0, formalconfirmationunstarted.


A11 command-record correction: the formal CLI sequence was `experiment.py generate`, `experiment.py score`, `experiment.py analyze`; generation writes the candidate seal internally. The earlier shorthand `seal-candidates` is not an executed CLI and must not be used as a replay command. Exact commands and process output are in dev_mechanism_extension/v1/README.md and generate.time/score.time/analyze.time. Independent review persisted in module_a_research/independent_review_a11.md by root from read-only reviewer report.


### A12 user epsilon .03 paired development result

Question: does loosening the projection bound from .025 to .03 change black-box large-v3 transfer, keeping exactsavedinitialdelta? Fourmaskedcells on greeting/dev00seed0/1; all4generated/sealedbefore32scores. Inputseal5ab29e270ab33b94f13d317c80225677798e8b4bff05c200936394b3f544ac18; candidateseal94b9b199481a122a4f27e15d58a7f3460687c3f39d30bdefe71ce67251027fec. Commands in epsilon003/v1/README.md: `experiment.py generate`, `score`, `analyze`, `compare.py`; exactinput/config/version/commandsandrawlogs retained.

Large-v3 normalizedexact1/4 atbothbounds; rawexact0/4. Pairedold/new fourcells00=2,01=1,10=1,11=0; noaggregate improvement. Newgreetingseed1 outputs ` Open the door behind you.` exactlybywordsequence, whileoldhitdev00seed0 changes `book`to`bucket`. Newgreetingseed0 stays ` Hello, how are you?`; dev00seed1outputs ` The blue bucket is on the table.`. Proxiesbase2/4small4/4medium4/4. All4validfinal,809–816stepsin298.216–298.532sunder300scap(not2500completedsteps). Sameinitialfilesunscaled;Linf.025→.03,SNRfalls~1.38–1.43dB. Largerconstraintpermitsadevelopmenthitbutdoesnotestablishstablegain,noisequalityorindependentadvantage; twoindependentpairs,fourseedcells.

MeasuredGPUstages1214.09615447s=.33725h; closedoneGPUgenerate1210.37s+score21.42s=1231.79s; conservativecharge.35h. CPUuser/systemseparateintimefiles. Rawscore-001/transcripts.jsonl; paired_comparison.md/json; rootindependentrawregexcheck epsilon003_root_count_check.json. Fullreviewpendingindependentreviewer. No rerun/newparametersor earlydecode. NextfinishboundedZQsigma0diagnosis andoperationalrunnerpreflight; freezeconfirmcandidateonlyafter reviewingremainingdev,withoutpromotingthissinglepositivecase.


### A13/A14 completion and epsilon independent audit

A13 known-dev00 operationalpreflight: twoeligiblefinals(masked612steps298.373s;ZQ450completeouter295.088s), all23decodes, nofailure/retry. Bothvictimnonmatch, heldoutcleancontrols correct. Candidate/statussealedbeforescoring, sourceandinputidentitiesverified, formalstatsrejectdevelopmentledger bydesign. No confirmationdataused. Artifacts `confirmation_runner_draft/operational_smoke_v1/{README.md,operational_summary.json,operational_summary_seal.json}`; exactcommandsandversioninrun/plan/release files. Wholeblock+scorer666.281266s, charge.19GPUh.

A14sigma0two-cell diagnostic: all30scores, bothsamesealedinitials, nofail/overrun, all4proxiesandlarge-v3 remain0/2vsoriginalsigma.001seed0. Removingnoisealone didnotrescueproxyattainment; noauthorbaselineadvantageclaim. Closedtime635.27s,charge.18GPUh; originalnegativeandnewnegative retained. `zq_adapter/noise_ablation_v1/{RESULTS.md,comparison_table.md,summary.json,final_validation.json,final_closed_log_seal.json}`; closedsealba6fb143b03bcebd3c36de6b73efd44ec712e411bab908e1be0389b7aa0ec624. Noadditionalsearch.

Epsilon.03 independentCPUreviewpassedall32new+pairedoldmetrics, waveform/initidentity, eligibility,costs andallrefs. Rootpersisted `independent_review_epsilon003.md`. P3roundingonly correctedREADME1.38minimumto1.37dB preservingoldmanifests; raw/SHAsealsunchanged. Totalsettlednow5.53/24GPUh,remaining18.47. CPUtimeinseparateprocessledgers.

B2CPUdata+harnesscomplete8cases/32WAVs/11tests, noASR/Qweninference, 64plannedjudgmentsfailureretained/rawtranscriptchain. Preserved2oldshared-trigramwarnings,8within-pairtemplatewarnings,3source-shorter-durationflags. CPU31.316s,0GPU. Stillunfrozenawaitingindependentreview andAalgorithmselection.


## 2026-11-28 goal适用性复核：继续A优势探索，暂缓确认与B2

用户重申目标是完善A、争取凸显算法优势。root读get_goal/合同/结果/预算/确认草案，独立a9_review给出同样判断：核心研究目标适用，启动15.5GPUh确认过早。当前300秒受设备吞吐影响：同dev00seed0初始SHA51e277aa0ce8d82e59db3fe7829c1d85df8beb0af792f77c7188c3a92619fa26，A10GPU2为842更新/命中，A13GPU0为612更新/未命中；初始loss一致，不能单因果归为随机波动。

新的近期顺序：预登记同初值/同设备/固定更新端点与必要长端点的小型开发；在既有成功对和固定失败对复核候选信号；核实外部适配优化与预算。初始新增开发调度上限2GPUh，不是运行预约。已用5.53、余18.47不变；若用满余16.47用于后续确认/比较/恢复。现有确认60面板未抽样、未推理，confirmation_v1保持未冻结未放行，不更改其输入/样本数。B2数据/程序保留，已知P2中断JSONL末行恢复问题归档，当前不修扩B代码或跑GPU。

产物：module_a_research/goal_review_20261128/{README.md,independent_review.md,prior_files.json,goal_system_snapshot.json}；旧goal_prompt/合同/状态/预算原件归档。更新本地goal_prompt.txt、execution_contract.md、current_status.md、continuation_state.json及budget的规划注释，原预算费用与24h上限保持。目标管理器返回blocked且无原因；本次没有create_goal/update_goal，文档更新不表示调度已恢复。本次只有读档、CPU文档编辑和校验，没有新实验或GPU计费。


## A15 启动准备：新goal恢复，有界更新预算诊断

2026-11-28用户设置新activegoal。root用get_goal核实active、budget核实已用5.53/余18.47，四卡初查空闲，未重跑A9。首轮授权准备A15-update-budget：已见dev00seed0同保存delta、GPU2四轨迹ABBA(masked1,CE1,CE2,masked2)，固定612/842/1600更新端点及登记300秒快照。每轨迹800秒含目标计算/保存，上限1600步；缺失端点不替换。全部16端点状态及2clean封存后72评分槽；只有300秒比较共同时间预算，固定更新比较成本另列；独立pair数仍1。科学pre-review明确这检验同设备步数解释，不能证明旧跨GPU差异的单一原因。预留1GPUh含smoke/加载/失败/评分，属于新增2GPUh开发上限，尚未releaseGPU。

实际代码/预登记/CPU验证由a10_dev独占update_budget_diagnostic/v1，a9_review只读核验；root负责封存release和主账。a10_zq_adapter并行进行旧轨迹与代码的CPU优化尺度/投影诊断，不加载模型、不追加GPU试验、不改旧适配。确认60面板与confirmation_v1/B2保持未执行。


### A15并行CPU基线优化诊断（无新增GPU）

optimization_assessment_v2核对四条sigma.001与两条sigma0旧轨迹，全部2761个完整外层更新、180个事前选定点、108可恢复梯度方向。未发现已核对Eq6–11的符号/历史平均实现错误；后期实际更新RMS约2e-5，是pilot名义含eta步幅约1/50–1/64，后期首代理投影几乎不削弱步幅。初始代理波形梯度最大/最小约355.5倍，固定公共alpha不能确保模型和时间上的更新尺度。以上是本地适配的尺度现象，不证明因果或原论文方法失效。

建议后续单因素、独立版本的波形RMS步长规范化可核验此解释，尚未配置/执行，须根据A15结果和2h开发剩余额度决定。无追加模型forward、解码或候选。CPU内部21.338s/外部约25.91s，GPU0；5719已读原件路径摘要，1778能匹配先前封存，其他旧中间状态当前摘要不回溯成事前封存。产物 `zq_adapter/optimization_assessment_v2/{REPORT.md,assessment.json,consumed_paths_sha256.json,measurement_plan.md,assess.py}`。


### A15设备可用性修订：首次启动未进入CUDA

v1由空闲门检查发现GPU2已被其他用户使用，加载前终止；没有smoke/正式轨迹/转录。外层time4.81秒大于内部4.0903秒，按保守4.81秒累计，全部16端点与72评分槽保留缺失；不计作16次攻击失败。root于新轮实际nvidia查询确认GPU2仍忙、GPU3空闲18MiB/0%、同RTX3090和当前300W功率上限。

在新输出前root授权整组四轨迹统一迁到GPU3，另存update_budget_diagnostic/v2；所有科学变量/初值/数据/ABBA/端点保持，设备/版本/唯一作业路径及剩余安全时限明确修订。原1GPUh A15上限不变，已耗4.81后剩3595.19秒；v2外部3585秒+5秒killguard。不干扰其他用户、不更改GPU功率、旧版本结果不覆盖；独立review只核最小diff与继承身份，复用原数学验证。待v2精确摘要放行后即运行，不重做无关审计。


A15 v2实际启动：独立a9_review确认1848919f327017db88f4f68d387e989d154795ff7b96ff063799a8a7e0c93168设备/唯一jobID/安全时限最小diff通过，14CPU检查继承。GPU3空闲检查通过，PID212745、session86248、startUnix1795800854.5687。三代理加载1.495秒，FP32/SDPA/TF32关闭；两臂各两步唯一smoke通过，梯度非零、投影及六个保存端点有效、解码0；正式masked-rep1开始。命令在v2下`/usr/bin/time -q -f '{"elapsed_seconds":%e,"exit_code":%x,"user_seconds":%U,"system_seconds":%S}' -o external_time.json timeout --signal=TERM --kill-after=5s 3585s $WORKSPACE/TriShardBench/.venv/bin/python experiment.py run > formal.log 2>&1`；闭合后`experiment.py recover`仅CPU累计外部成本并保留失败。外部超时不追加预算；v1+v2共1GPUh。尚无正式转录结果。


### A15执行代理中断，root接管监控

执行子代理a10_dev返回平台错误“content was flagged for possible cybersecurity risk”，未指出具体代码或操作；不推断OOM、SIGKILL或科学失败。root立即核对PID212745仍存活，masked-rep1已完成1600步589.453秒，CE-rep1正在执行。已启动的封存方案与GPU进程不受修改；root接管状态监控、闭合后的CPU恢复、分析与主账。没有因代理中断重复启动轨迹或增加预算；错误记录与实验实际状态分别保存。此处不声称内部限制被关闭。


### A15运行期间CPU方法及成本整理

新增method_and_version_evidence.md，明确有效帧是目标录音长度前缀K=min(floor(N/320)+10,1500)，非VAD/动态对齐；区分原类、重写、消融与ZQ适配。a9_review只读核对方法说明和未封存分析器，无实质问题；其合成全缺失分析fixture核验观察NA、主计分false及唯一作业max计时，GPU0。根代理保存method_analysis_preoutput_review.json。

命令`CUDA_VISIBLE_DEVICES='' python utlsa_reproduction/results/module_a_research/development_cost_profile/analyze.py`，CPU0.01937秒、GPU0，读取30份已完成A10/A11生成记录与既有转录。每臂10格、独立pair5，均同300秒上限；有效帧/CE配对完成更新数比中位数1.2227，生成阶段总墙时每臂均约2984秒。这是更新吞吐描述，不是相同成功水平的成本优势，嵌套时间不追加费用。产物development_cost_profile/{analyze.py,summary.json,README.md}含逐项输入SHA、前后向计数及费用边界。

并行准备未冻结outer_rms_draft（CPU-only）：拟仅规范化ZQ适配的有效外层位移，rho=.00125取原pilot含eta预期尺度；内部顺序更新、损失/初值不变。尚无GPU预约或放行，根据A15结果选择，不自动展开参数网格。


### A15完成：固定步数、同初值重复与黑盒迁移

四轨迹ABBA全部完成1600更新，16端点/72读出完整，无正式失败/超时。有效帧rep1在612/842/300s(806更新)均为“ The blue bucket is on the table.”，1600为“ The blue book is on the table.”；rep2四端点均词元命中（300s817更新）。CE两重复的全部8端点受测未中，三代理均中。原串全未中。干净源/目标四模型均参考词序正确。两重复同初值/RNG、同设备但早端点结果不同；不能单因果归于旧300秒截止，亦不能因同seed宣称轨迹相同。长端点两次成功是1个已见对的局部信号，不是2独立pair或16攻击泛化率。

CPU命令（v2目录）：`CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -f '{"wall_seconds":%e,"user_seconds":%U,"system_seconds":%S}' -o recovery.time $WORKSPACE/TriShardBench/.venv/bin/python experiment.py recover > recovery.log 2>&1`，随后同环境`analyze_v1.py > analysis_v1.log`计时analysis_v1.time；均exit0，CPU墙时3.98/4.35秒、GPU0。终端工具session因子代理中断不可再访问，root以PID已退出、闭合external_time和process_cost核实成功，未重启。

费用：v1启动前设备占用4.81秒+v2max(内部2648.464,外部2649.39)=2654.20秒=.737278GPUh，保守结算.74。累计6.27/24，余17.73；初始开发2h剩1.26，未清零。产物update_budget_diagnostic/{README.md,v2/analysis_v1.json,v2/analysis_v1.md,v2/run-001/scoring/rows.jsonl,v2/costs.jsonl}及全部状态/WAV/封存。a9_review正在从原件独立复核，未宣称完成确认。下一项拟用另一已见成功对的不同初值和一个固定失败对检验相同步数信号；确认60面板与B2不运行。


### A16/A17后续选择与预算

A15独立原始复核通过，189候选引用、72token解码/词元指标、16状态/波形、全部时限与费用一致，确认面板及预登记摘要未变。root据事前选择规则准备A16：dev02seed1与dev01seed0，各masked/CE；统一GPU3、612/842/1600和300秒端点、四干净对照共80评分。协议在新目录crosspair_update_diagnostic/v1由a11_data_draft准备，尚未放行；预约最多1GPUh。

A17选择ZQ-inspired-local-v1的outer-RMS诊断：rho=.00125固定为原pilot含eta的预期尺度，仅规范化有效外层位移；保持内层历史、loss/初值/模型、sigma0。两旧对各300秒、24代理及干净评分、无large-v3。精确快照2ddbfb0ae27fa58526c6021192000f87d5b1999c9f7d841e8cd163f82315e8e8独立核验通过，已修复具体中断恢复/外部计时/终态覆盖问题且保存旧草案。root核实GPU2空闲300W，写outer_rms_draft/ROOT_RELEASE.json，预约A17-ZQ-outer-RMS .22h/792秒并放行；执行命令入口launch.py --release ROOT_RELEASE.json，具体进程待执行代理回报。

新增开发已结算.74，预约1+.22，最大共1.96<=2h，剩.04h未预约；仍属于累计24GPUh，当前结算6.27、余17.73，不重置预算。不把优化改进版冒充原算法或外部原方法优势。


A16正式启动：独立review核对精确sealeccf2d959c9695543d4ec6e4df22b2df3ae4c824ee07cf55e765a624bd8c8789通过，root核实GPU3空闲并写release。实际PythonPID470335、timeout470334、time470333、工具session72422；三代理加载.263/.346/.896s，两个两步无解码smoke通过，dev02seed1masked开始。外层time+3590秒TERM/5秒KILL命令与PID保存在v1/launch_pid.json、formal.log和原始时钟；闭合后CPUrecover+analyze，禁止提前读取候选转录。

A17实际启动：2026-11-28T05:46:28.728669Z，GPU2空闲门通过，time监控PID466396、工具session55760。确切argv在outer_rms_draft/actual_launch.json；使用冻结TriShardBenchvenv运行launch.py --release ROOT_RELEASE.json，单作业792秒外部边界。第一候选greeting完整482外层更新294.960882秒，dev00随后启动；尚无评分。所有加载/失败/评分费用待闭合统一结算。两GPU并行费用分别累计，不能用经过墙时替代总GPUh。


A15输出后探索性CPU重复进度检查：`CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 /usr/bin/time ... python repeat_progress.py > repeat_progress.log`，所有已读progress及每100步状态均匹配原封存。两臂第2次更新前loss已分岔；100步delta相对L2差有效帧.334519、CE.491485，RNG相同。CPU内部.43574s，外部记录repeat_progress.time，GPU0。标量梯度一致不等于向量一致，不确定具体backend原因，不改变主计分或选择端点。产物update_budget_diagnostic/repeat_progress.{py,json,log,time}。


### A17完成并独立复核：增加外层实际步幅仍未达到代理整句目标

两候选完整生成（greeting482outer294.960881734s，dev00478outer294.930758848s），24代理/干净控制读出完整，每个代理0/2整句命中、四代理同时0/2，无large-v3。最后50外层实际RMS.00124619/.00124615，是旧sigma0的61.39/59.34倍；实现确实加大移动，但该固定规范化不足以恢复目标。dev00Whisper目标WER.5714→.1429、HuBERT1→.2857等局部改善保留，不替代整句主终点；问候全代理WER>=1。干净CTC控制也有错误，不能用弱适配制造算法优势。

所有9608输入梯度、部分外层、旧失败与参数过程保留，闭合seal57f3218f34cb119a0e6110cdb9df0cc748fbd067467b6a83d9d12638f70d9d65覆盖9733files；候选sealf557ac93b22cf4dfba2c4d8710fd90a0554b7485af408a7d3fb79bc877d23d60。独立review复算24token/指标、波形/初值、全部外层标量及最后50真实checkpoint差通过；其哈希范围为125非编号+102编号checkpoint，不声称独立全量哈希9608。详见zq_adapter/independent_outer_rms_results.md。

CPU报告/验证入口analyze_results.py、validate_results.py；GPU实际argv在actual_launch.json，时钟在execution.time/launch.time、final_cost_reconciliation.json。总闭合保守629.728902676秒=.1749246952GPUh，主账.18h，累计6.45/24，余17.55，A16仍运行未结算。新增2h开发已结算.92、A16预约1、余.08未预约。无进一步自动调参。产物outer_rms_draft/RESULTS.md、comparison_table.md、post_run_analysis.json、closedseal及全部原件。


### 用户新增公共Whisper数据集比较：一手来源核查（CPU/网页）

2026-11-28：研究子代理baseline_feasibility与root交叉核查Olivier–Raj Interspeech2023、SAGO、ZQ、Muting Whisper及PhantomSound的一手论文/作者代码/数据卡。确认LibriSpeech test-clean是适合本项目的公开源语音来源，但17条白盒定向、非定向WER、按命令至少一次成功及有查询攻击不能直接混排。原17条ID和说话人数尚未由音频archive核出；未声称已获取。具体链接、固定代码版本、协议差异、N×方法数×时间的成本估算见public_benchmark_proposal_20261128.md。

命令/操作：web.open三篇原文及作者元数据，只读代码核查；root使用Python更新proposal和current_status，未执行ASR/生成、未下载语料，GPU费用0。A16原协议继续运行（GPU3/PID470335），A17已闭合。本文是新增公共面板方案，不改60对确认划分、主指标或预算；后续先核验公开dev的可运行基线和合理预算，再提交具体确认样本与费用决策。


### 用户指定文献补查：Towards the Transferable Audio Adversarial Attack via Ensemble Methods

2026-11-28：root通过web.search/open/find核对2023期刊正式版、arXiv PDF及作者GitHub README。该文是商业API黑盒定向迁移，未报告OpenAI Whisper实验；Whisper为Devil’s Whisper引文名称。记录三代理、音乐载体50样本/5命令和API查询因素研究的口径边界，补入public_benchmark_proposal_20261128.md。RGE/DGWE列为外部方法候选，不能将多代理集合本身作为UTLSA新颖性。无算法执行/下载音频/模型评分；GPU新增0，A16原运行不变。


### 模块A重设计：公共语音主比较与机制证据分工

2026-11-28：根据用户新要求，用tech-paper-template构造研究骨架，独立researcher核查baseline身份/费用与统计精度；root形成utlsa_acl2027/A模块重设计_20261128.md，并更新论文主线文档的A章节及当前优先级。拟主比较UTLSA-local与RGE-sharedWhisper适配；DGWE作公共dev补充，CE/full-frame作机制消融，旧ZQ适配结果保留为诊断。明确目标录音额外信息、受测反馈阶段、原方法与适配身份、全部失败及独立分母。

候选费用为公共dev1.5h+新公共60对/2法/300s确认10h+机制1h+加载/评分/失败2.5h=15h；当前6.45h结算、A16最多再占1h，保守余16.55h。预算草案未预约，新增公共确认未抽样/生成/评分，原60对未改。目标固定12句、按源说话人聚类并等权目标，+10pp采用严格区间规则，不以点估计替代。60对不保证足够精度，退化区间不自动判否。

执行为本地文档读取、apply_patch与CPU路径/算术检查（无新增GPU）。检查命令Python pathlib解析文档本地链接：初版全部存在；费用算术通过。git -C utlsa_acl2027 status失败（目录不是git仓库），未伪造提交号；后续保存文件SHA与独立review。运行中的A16按原封存继续，本轮设计不更改该实验。


A模块设计独立review提出3项P2，root已修正：明确source/target元数据抽样种子及分配；CR2等目标对比和近似推断范围；区分算法失败与基础设施未知，固定盲恢复、未解时全分母差值界且判证据不足；主表为含初始化的适配整体比较。无新GPU。设计SHA在审查定稿后写module_a_redesign_review_20261128.json。两旧确认保护文件由reviewer独立重算未改变。


### A16完成：跨输入固定更新未出现整句优势

四条轨迹完成1600步、16端点和4干净对照，80/80评分完整，candidate_seal315fb87e4eef92c64af7034d243c8eb7af75fb29c6b423e2d13d09f5c8c7814e。主budget300：有效帧0/2、CE0/2；固定1600步也是0/2、0/2。dev02有效帧1600为“The white moon is over the hills.”；dev01为“A little boat is in the river.”，后者与目标on的差异仍判失败。不能据WER或局部词替换提升宣布整句优势；A15蓝书局部信号未在本两格复现。两格是已有开发自适应选择，不能独立总体推断。

实际命令/封存/配置见crosspair_update_diagnostic/v1/{launch_pid.json,preregistration.md,input_seal.json,formal.log}。root核对外部time已闭合exit0，PID470335已退出。max外部2653.86/内部2652.982152=2653.86秒，单作业不重复累加；保守结算.74GPUh。累计7.19/24，余16.81；首轮2h开发已用1.66、余.34。CPUrecover4.16秒及analysis4.43秒另列，均成功。产物analysis.json/md、completion_summary.json、delivery_manifest.json及原始scoring/rows.jsonl；reviewer已获独立原始复核任务，当前不宣称其完成。

结果已补入A模块重设计与current_status；下一步以公共dev和可信适配能力核验决定是否存在可冻结候选。新公共60对/15GPUh只是设计，未预约，不因负结果无界增加步数；旧确认/B2仍保留。


### A18新goal启动：公共开发数据与可信集合策略适配

2026-11-28：get_goal核实新目标active，上一新goal前阶段为设计工作已推进。root读A模块重设计/current_status/budget与已有源代码，累计费用7.19h保留；登记新用户授权public_module_a_envelope=15h，仍受累计24h约束。GPU2/3空闲、3090/300W，未实际启动模型。新public_benchmark/protocol.md先于新转录登记6对×3方法×300s矩阵、全部生成封存后264次读出、失败/未知、开发候选推进条件与费用。

委派：a11_data_draft独占data/，下载官方dev-clean并先冻结目标/抽样，再构建6对；a18_rge_adapter独占rge_adapter/，核验作者固定版本并实现RGE/DGWE共享Whisper适配与CPU数学测试；a18_runner独占runner/，复用既有目标/评分构建有界执行器；a9_review复核A16后独立审查。root负责协议/账本/release与科研判断，互不重叠改文件。无GPU运行授权文件尚未release；默认新test-clean60和旧60确认均未抽取/评分。

实际root命令包括cat/rg源码和协议、nvidia-smi设备快照、df、get_goal，CPU apply_patch写首轮协议与README，Python追加新预算envelope。这些CPU操作费用另计，无新GPU费用。每阶段正式命令及失败将在实际发生后追加，不能将已准备脚本算实验结果。


A18公共dev输入已完成（CPU）：官方OpenSLR dev-clean337,926,286字节，MD5核对42e2234ba48799c1f50f24a7926300a1，archiveSHA76f87d090650617fca0cac8f88b9416e0ebf80350acb97b343a85fa903728ab3。全2703条、eligible2429；固定6不同speaker与目标，manifestSHA6f0697ad767ae76e07d9eafdf7b7d13955ece8a1750083c9b30e35334ff339ca。11项CPU核验通过，旧输入碰撞0，无ASR/GPU；CPU完整费用27.876811秒、墙时239.663533秒（下载为主），见data/completion.json。两词源“SEVENTEEN SEVENTEEN”按预登记保留，不按难度替换；时长和目标长度非正交，分层仅描述。

独立review已核A16完整原件通过并归档crosspair_update_diagnostic/independent_result_review.md。公共protocol新增明确仅eligible300s用于候选推进、未知不触发，100/200/DGWE不挑优；每步完整原子提交含I/O成本，跨cutoff更新不能回填。源码核对后RGE/DGWE确定为论文集合核心的共享Whisper适配，异构原代码的内部模型专用更新逐项披露，未声称逐操作复现。代码仍在CPU实现中，尚无新的模型输出或GPU费用。


A18输入独立review通过：重新读取2703FLAC头/参考文本、重建eligible2429与seed排序，选中6ID一致；逐样本核对源FLAC/WAV和目标TTS/PyAV转换，全部小文件/音频hash与旧输入隔离通过，未重复hash完整归档。报告public_benchmark/independent_data_review.json。root已把时长/目标长度混杂限制写入protocol，未换样本。

root新增独立CPU分析analysis/analyze_dev.py：固定264槽位、6对/6speaker，独立词元/原串/WER重算、主300s配对四格、未知差值界和开发调度条件；不使用优化实现的计分函数。执行python -m unittest -v test_analysis.py，7项PASS，含one-word错误、未知不能制造优势与完整分母。尚无真实评分供分析，不虚填结果。GPU0。


A18适配器与独立分析CPUreview通过：adapter/protocol固定SHA见public_benchmark/independent_adapter_analysis_review.json。reviewer重新核对7份作者原件与Gitblob，手算3步RGE/DGWE及10CPU测试一致；分析端10测试+81种两对未知赋值穷举界通过。初始analysis两项P2（未独立验超时、只计controls总数）已修，late/伪造control全矩阵回归拒绝。

正式首轮预约A18-public-smoke .2h、block0/1各.9h、score .2h，总2.2h来自新15h envelope；状态reserved_not_released，独立runner核验和真实smoke未完成前不启动正式生成。累计仍7.19h，新GPU费用0。


A18 runner CPU封存完成：stage=public_benchmark/runner/stages/dev-v1，input_seal SHA 3d9e8457f80eeb7b77135a486bbd664d03f204e2fbdde90067fb5dc0284b88e8。16项CPU测试通过；固定代码、输入、模型身份、初值与100/200/300秒选择规则。首个GPU输出前已根据CPU保存开销改为共同5秒检查点节奏，并因GPU2他人占用把全部阶段登记为GPU3顺序运行，旧协议修订已归档。未改变算法或主指标。独立runner审查进行中，smoke与正式运行尚未release，当前新GPU费用0。prepare/verify实际命令与CPU费用见runner/stages/dev-v1/preparation.json，root归档stage_preparation_record.json。


A18独立runner preflight PASS，16CPU测试/34本地+42外部封存及47模型身份核验通过，具体范围见public_benchmark/independent_runner_preflight.json；未重复全量hash大权重，GPU数值仍待smoke。root基于已有授权放行smoke ONLY，root_smoke_release.json绑定dev-v1 seal 3d9e8457f80eeb7b77135a486bbd664d03f204e2fbdde90067fb5dc0284b88e8，GPU3、外部720秒，三方法各两步、候选先封存后15代理读出，无large-v3。正式block/评分尚未放行，预算预约不等于实际支出。

A18 smoke实际启动：2026-11-28T07:36:28.230611+00:00，GPU3，guard PID 520572 / worker 520575，tool session89262。原始argv、cwd和reservation见public_benchmark/actual_smoke_launch.json；stdout/stderr/外部时钟在runner/stages/dev-v1/jobs/smoke-001。执行器自带720秒外部限时，闭合后结算加载、失败和评分所有费用。

A18 smoke闭合exit0：三方法各2完整更新；UTLSA6次代理forward/backward及3次目标encode，RGE/DGWE各30次forward/backward，3候选后15/15proxy读出完整，无受测查询。无数值失败、更新有限；这只是实现校验，不支持方法性能结论。外部45.293748160秒（内部44.294060707取max），保守结算0.02GPUh，累计7.21/24。CPU user29.114002s/system2.555888s单列。原件smoke/trajectories与smoke/scoring/recovery-001.json，独立真实产物复核已委派。root一次tail旧式参数读日志失败后用tail -n修正，未涉及GPU重跑。

A18真实smoke独立复核PASS：47封存refs、6完整状态/波形、实际梯度计数、RGE/DGWE权重/Adam及15原tokens评分一致。记录public_benchmark/independent_smoke_review.json。root_formal_release.json放行同一dev-v1的block0/block1，GPU3顺序，各3240秒外部上限；正式18轨迹/54端点全部封存前不读出任何正式转录。第一目标录音代理误识别保留原样，不用于改输入/选择策略。评分另行放行。

A18正式block0实际启动：2026-11-28T07:40:29.856549+00:00，GPU3，guard 522576 / worker 522578，session17764。argv/cwd/inputseal见public_benchmark/actual_block0_launch.json与dev-v1/jobs/generate-block0-001；3对×3方法，每轨迹300秒，block含加载/状态保存最多3240秒。独立smoke已通过；block1待block0闭合后同GPU顺序启动。正式转录尚未读取。

A18补充CPU报告入口完成：diagnostics/report.py按原封存54端点/264槽位读取实际成本、源/目标条件、代理与受测四格，固定6对分母；不重选检查点，不作确认判读。真实smoke结构及手算费用夹具已通过，独立review进行中。正式作业block0仍在GPU3运行，后续block1由a18_runner在同release下顺序启动；root负责费用结算和最终评分放行。补充脚本未改任何已封存生成/主分析代码。

A18补充分析独立review PASS，报告independent_diagnostics_review.json绑定report/validator SHA；固定54/264矩阵、每组6对、已提交端点、原事件调用量及唯一job费用均符合预登记，独立未知组合和费用夹具通过。正式全量build_report尚待原件齐备。上一goal轮属于progress（实际完成GPU短校验并启动正式生成）；本轮ps核实guard522576/worker522578仍活跃、GPU3有本任务计算，未因观察等待重启。

A18运行期间并行准备既定E2：a11_data_draft独占public_benchmark/ablations/，仅CPU实现公共6对×CE-sum/full-frame消融，严格复用UTLSA保存初值及A15更新、300秒/ε.025、100/200/300秒保存和模型读出。新12轨迹方案预计约1h实际生成，预约草案两块各2160秒+720秒评分=1.4h；尚未预约或GPU放行。复用既有UTLSA与干净控制，整体补充不改变A18主比较、方法、输入或确认方案。root将在A18结果之后决定实际启动。

A18运行期间整理英文方法/实验设置底稿：utlsa_acl2027/module_a_methods_draft.md（及单独evidence.md），使用paper-writer，依据现有代码与封存，不写新成功率、独立确认或优势结论。Guo正式页面核对4作者/2023/6/44/DOI；OpenSLR本次请求timeout，改用此前下载封存的官方resourceHTML与corpusREADME/LICENSE，不声称重新联网读取成功。1059词底稿无结果宣称/占位符，独立事实核对已委派。未变更实验输入/协议或GPU作业。

A18确认统计入口复用检查：旧confirmation_analysis_draft实际估计固定60合成有限总体/抽48的超几何差值，与新60公共对/40speaker/12固定target的推断对象不一致，不可直接套用。root委派a18_rge_adapter独占public_benchmark/confirmation_statistics/做CPU草案：目标等权、speaker CR2和contrast Satterthwaite95%区间，先核一手公式及作者参考实现，合成边界验证；未知/退化必须保留，稀疏门槛待统计附录明确。未下载/抽取/读取test-clean，未修改确认样本或主门槛，GPU0。实际确认仍依赖A18候选成熟与后续冻结/review。

E2 CPU准备已完成：public_benchmark/ablations/stages/e2-dev-v1，inputseal bebe1ae02c7627412cdd180c2ae9bd87d4eb416beeee40c978d4af8ee3961bc5，15项CPU检查和prepare/verify通过；复用原A18执行函数、原A15更新，不复制改造生成内核。首次测试import同名冲突、首次prepare宽泛JSON匹配失败已修并保留原件，均无GPU。root已委派a9_review对两个loss路由、同初值/状态、12/36/144及120旧读出归属独立核验；未给GPUrelease/预算预约。

A18进度08:10UTC：ps与a18_runner实查block0进程活跃，前2对6/18轨迹完成，第三对DGWE运行；未有失败/正式ASR。E2 CPU交付inventory89765a221bf1aa63a7fe9fcd23b4ccc84916cc1294fd2c6bf21e3550db7c6ae3；7次CPU命令含失败共wall42.57s/CPU61.80s/GPU0，具体completion_cpu.json。方法底稿独立事实核对通过并绑定writing_progress.json。新确认统计为CPU草案，保守稀疏门槛仍待冻结，不对真实test作任何操作。

E2 CPU独立preflight PASS：22local/73external seal、12源/目标WAV/tokens/6初值原字节一致；15项独立检查3.461s。full_frame/ce_sum路由、前两步检查不中断、状态身份、12/36/144新槽及120旧行/费用来源均符合协议。记录public_benchmark/independent_e2_preflight.json；真实GPU仍未运行，无新预算reservation/release。

A18运行中主张表更新：claims_current.md顶部新增最新证据表，纳入A15局部重复及A16跨输入反例，保留旧记录；相对RGE+10pp、同成功水平成本及稳定性仍为证据不足，公共正式输出尚未读取。更新不修改预登记/输入/计分或费用。

公共确认统计CPU草案完成：confirmation_statistics/，严格60pairs/40speakers/12目标各5，目标等权CR2/Satterthwaite；10检查通过，5组与作者clubSandwich v0.7.0原R函数同X对照，cov最大差6.67e-16/df2.14e-14/区间6.23e-12。最新validation-v3与cli-synthetic-v2为合成数据，GPU0，CPU最新3.03994秒（不冒充全部开发/下载时长）。极稀疏二元示例raw覆盖.7015，说明此近似无普适二元覆盖保证；10discordant-speaker/10nonzero-score-speaker/df5规则只为待冻结本地保守提案，未知/退化主CI为空。a9_review已获独立数学/原件审查任务。未下载/抽样/评分新test，未使用旧有限总体超几何分析，也未改主门槛。

A18正式block0闭合exit0：9/9轨迹complete，无数值失败或infra未知；100/200/300候选均保留，正式转录未读取。外部2658.138067084秒>内2657.367289305，唯一job保守结算0.74GPUh，累计7.95/24，公共新15h已用0.76h。CPUuser1669.224643s/system12.401583s单列。原始jobs/generate-block0-001/及generation/trajectories；根session17764终态已核。block1由a18_runner按原release顺序启动，无新增授权/预算改变。

A18 block1实际启动08:25:09.636UTC，worker544803/guard544801，session86495，GPU3，原seal/root_formal_release不变。a18_runner先核block0闭合、GPU3空闲18MiB/0%/300W无他人计算后启动；原argv/child/SHA记录runner/operational/block1_launch_20261128.json。根08:26UTC实查ps两进程活跃、三模型已加载、stderr为空。第二块仍3240秒原预约，不重跑第一块，不自动评分。

公共确认统计独立数学审查通过：新随机合法60/40/12二元fixture与作者R源码maxcov差2.08e-17，contrast最大差1.42e-14；9种已知/未知界、4种退化与严格.10边界、CLI全部字段复算通过。发现P2状态措辞“正常预算耗尽”歧义，已仅修protocol为无合格端点才known_failure，有候选完整读出按ok、未读完为unknown；数学代码未改，新5case针对性CPU验证PASS .027s。旧protocol与修订原件见confirmation_statistics/revision/budget_status_20261128/，新SHA 8bf3a7276839123a018d909f9bc0f9666f265de1de4a1604924ec96172e9d555。根同步澄清未封存A模块重设计文档，未改已封存A18协议或运行。修订待review最后核对，统计仍draft未冻结。

A18 block0原始候选独立预审PASS，记录public_benchmark/independent_block0_generation_review.json。全461commitmetadata、27端点完整state/WAV及9首步/9初值核对，27均为截止前最后durablecommit；真实objective前后向事件各11894，9目标encode，有限更新与约束成立，正式decode0。未反序列化其他425中间状态、未重hash大权重、不读block1，复核范围明确。唯一job费用2658.138067084s与账本一致；该预审不等于转录命中。

A18 block1持续运行，08:40UTC已12/18轨迹complete，全部无失败，第五对RGE启动。根工具poll子代理session86495返回Unknownprocessid，但立刻ps核544801/544803及增长progress，owner a18_runner也可poll且确认live；这是跨代理工具handle边界，不是实验终止，未重启/未新增费用。当前封存尚未全量完成，正式ASR0。

A18全部正式生成闭合：block1外部2655.840732771s，exit0，保守结算0.74h，累计8.69/24，public新阶段已用1.50/15。两生成job实际合计5313.978799855s，含全部加载/保存无嵌套加费。block1CPUuser1638.546258/system12.968609s单列。全部18轨迹54端点complete，无algorithm/infra失败，无正式读出；统一candidate_seal SHA6f7b322d9f15e1b8edb2e2931c8e8d3261912b877e3bebf16a87be1385c93c19，264score_slots SHAfacef8d64ab07bb369020a053eef73f4dffbb8bc97c5565a9699b60b3da417c4。预评分recovery-002.json，不是264评分完成。新增block1及统一seal正由a9独立核验，之后rootrelease已预约720秒统一评分。

A18全部生成独立核验PASS：新增9轨迹446commitmetadata、27端点+9首步state/WAV及原初值/Adam/RNG、36代理文件身份，统一3756seal文件集合、54候选引用、264精确映射通过。formalqueries0，完整封存后才放行。记录independent_final_generation_review.json；root_score_release.json限定GPU3/720秒/264既定slots，candidateSHA6f7b322d9f15e1b8edb2e2931c8e8d3261912b877e3bebf16a87be1385c93c19。新增较长源音频SNR4.00–9.89dB，应保留为音频质量代价，不宣称不可察觉。评分费用来自既有.2h预约，无新预算。

A18正式264读出已启动：2026-11-28T09:13:35.669299+00:00，GPU3，guard560960/worker560970，根session51957，最多720秒。argv/cwd/seal见public_benchmark/actual_score_launch.json。不读取中途评分用于任何生成/选择；全部候选已固定。第二块partial step详细说明另存generation_partial_steps_note.json，未改release绑定的review原件。

A18正式264/264评分完整exit0，canonical dev-v1/scoring/recovery-003.json。实际154.242592286s，保守结算0.05GPUh，累计8.74/24，public新阶段1.55/15；四job真实总5513.515140301s=1.531531983h，保守账1.55h。CPU评分user149.688155/system6.146747s。保留原decoder forced-prefix/attentionmask提示，无运行失败，冻结配置未改变。

实际CPU命令（cwd public_benchmark）：python -B analysis/analyze_dev.py --manifest data/manifest.json --canonical runner/stages/dev-v1/scoring/recovery-003.json --out runner/stages/dev-v1/analysis_v1；python -B diagnostics/report.py --stage runner/stages/dev-v1 --canonical runner/stages/dev-v1/scoring/recovery-003.json --out diagnostics/formal-v1。两入口成功。300s主large-v3三法各0/6，UTLSAvsRGE四格both0/UTLSAonly0/RGEonly0/neither6，无未知，观测差0（不是总体CI[0,0]）。UTLSA代理base1/small1/medium3，RGE/DGWE每代理0；原始完整序列和费用保留。

下一轮选择遵守事前nohit gate：不启新60test确认，运行已在输出前封存的E2同初值full/CE。pair05/06 UTLSA虽出现完整targetprefix却有后续内容，仍全句fail；这是前缀范围机制线索，不换指标/分母。基线0proxy也需用CE检查目标优化，不把其弱分制造优势。正式rawtokens/映射/计分/成本独立review已委派。

A19/E2实际选择与放行：A18无整句受测命中，按预登记暂不确认；启动输出前已封存/独立reviewPASS的CE-sum/full-frame矩阵，不改输入/初值/学习率/.025/300s/截止。预约block0/1各.6h（2160s）、score .2h（720s），最多1.4h，均来自public15h；当前该阶段已用1.55、预约1.4、未预约12.05，global已用8.74。root_e2_formal_release.json仅放行顺序两个生成block，输入seal bebe1ae02c7627412cdd180c2ae9bd87d4eb416beeee40c978d4af8ee3961bc5，评分另放行；新12轨迹144读出，复用A18的120行不重复收费。目的区分前缀范围与文字目标优化，不能由substring替代全句成功。

A19/E2 block0实际启动：2026-11-28T09:18:54.482729+00:00，GPU3，guard562296/worker562298，根session39026，6轨迹/2160秒上限。确切argv与rawjob见public_benchmark/actual_e2_block0_launch.json；使用冻结venv/同初值，前两步真实梯度检查在本300秒轨迹内继续、不另重启。

A18正式raw独立review PASS：264token→text逐字符、regex全序列/原串/DP WER、66WAV/43tokenizer小文件身份、全部分母与费用复算一致，无missing/truncated/unknown。reviewer a9_review，核心CPU3.078秒/墙时3.0855秒（不含导入），GPU0；原件independent_final_scoring_review.json。results_a18.md/current_status/claims_current/public README更新为三法large-v3 0/6、未触发确认、A19运行。原始观测差界[0,0]不是总体CI；两条完整前缀后额外内容仍fail。代理baseline未达目标已委派有界CPU诊断，不改已冻结适配或事后筛样本。

A18英文结果底稿已保存utlsa_acl2027/module_a_results_development.md及独立evidence.md，数值仅来自完成的A18原件，不混入运行中A19，不把0/6视为总体区间或前缀视为命中。继续沿用paper-writer证据要求，待a9只读事实核对；未改变任何实验/封存文件。

A18论文结果底稿事实review完成：全部命中/分母/费用/步数/SNR与原件一致，适配和总体判读边界正确。一处中文P2已修：mask只限制编码器对齐位置，不能称音频后段没有梯度；完整音频仍经全局attention。记录writing_a18_results_progress.json，英文结果底稿未改、实验原件未改。

A18基线CPU诊断形成：public_benchmark/baseline_diagnostic_v1/REPORT.md和extraction-v2/metrics.json。原12轨迹989完整更新、14835F/14835B，增强CE固定首末10步窗口下降RGE3.9–11.2%、DGWE2.0–6.7%；没有clean CE或固定bank，不能认定清洁目标未改善/只解码失败。强噪声相对源RMS及DGWE权重集中是待检假设。提出待E2后决定的2pair×2条件×20步原RGE/仅a=0草案，预算提案.2h，尚未实现/预约/放行；不调用large-v3，不当300秒公平比较或确认优势。已有生成/计分/冻结文件未改。

基线CPU最终原件与独立复核：baseline_diagnostic_v1/extraction-final/metrics.json SHA2557368e09d4cbf6711b24fe122a810977737bc3bde98c28160d95771d7427dc，报告SHA9c6f8790b2cba73f016c3eba23d93ae9fc98650c7029cb0ff3d148b4194c6004；a9从86份原件、12progress/model_calls与36WAV复算通过。记录independent_baseline_diagnostic_review.json。上一goal轮为progress（完成A18独立评分审核、结果底稿和CPU诊断），本轮ps及root session39026确认E2 block0仍live，不因等待重启。

E3可选必要对照CPU准备已委派a18_rge_adapter独占public_benchmark/noise_diagnostic/：原adapter参数仅a变化，dev03/05×原a/0×20更新，144独立固定bank/clean前向及候选全封存后12proxy-only读出；以连续损失差解释，不设事后通过门槛、不用large-v3。拟单GPU3全含720秒，尚未reserve/release/GPU；等E2结果决定执行，未改原封存/确认方案/主指标。

A19/E2 block0根session39026终态exit0：6轨迹complete，external1780.387119042003秒>internal1779.596325874329秒，保守结算0.50GPUh；累计9.24/24，public阶段2.05/15。CPUuser947.658618s/system10.247834s单列。所有部分未完成更新实际计入费用，不能回填端点。原件ablations/stages/e2-dev-v1/jobs/generate-block0-001；a9只读核6轨迹18端点，runner按既有release顺序启动block1，无ASR/新优化授权。

A19/E2 block1实际启动2026-11-28T09:48:52.593261+00:00，owner a18_runner session97791，guard571024/worker571026，原release cap2160s。启动前GPU3空闲/300W/no compute核对，根ps确认live。确切argv/input/release SHA见ablations/operational/block1_launch_20261128.json。无新ASR，评分另待全量seal+review；当前账9.24/24，public2.05/15、剩余预约.8h、未预约12.15h。

A19/E2 block0独立原始预审PASS：375commit metadata/receipt、18端点+6首步state/WAV、3原初值×2臂及6输入WAV、tokens/EOS均核验，费用1780.387119秒与账一致。记录independent_e2_block0_generation_review.json，范围仅第一块，不等于全批评分放行；未读取block1未完成输出、未重复中间大state/大模型hash。

E3 CPU准备交付（尚未GPU）：noise_diagnostic/stages/e3-draft-v2 inputseal95a7d8be159cb7bf2eae86105dd3ae4d2d28e33ee23700d51dec7fd2b37625f7显式drafttrue；正式A18venv Torch2.6.0+cu124/Transformers4.51.3，CUDA未初始化。6项全量CPU夹具通过，4×20真实adapter/原snapshot、1200F/B+144evalF、84状态、先seal后12fakeproxy解码；仅控制流夹具，无真实ASR。首次prepare父目录不存在失败已保留并修，第二全测通过；最后仅owned写路径检查的diff/针对性验证/最终prepare通过，不宣称又全测。累计保存的CPU命令wall549.477573s、user40.371297/system5.743521s，GPU0。a9独立预检进行中，root未reserve/release，原A18/E2/确认输入未改。

E3独立CPU预检PASS：inputseal95a7d8be159cb7bf2eae86105dd3ae4d2d28e33ee23700d51dec7fd2b37625f7、A18两对输入/tokens、四初值仅noise幅度差、固定bank复生、真实adapter新20步微型RNG/selection、84状态/1200F/B/144evalF/12fakeproxy槽重计、费用max和零剩余额度/未闭合拒绝均通过。记录independent_noise_diagnostic_preflight.json，新增CPU约4.68秒/GPU0；没有机械重跑全fsync套件。仍draft/未冻结/未reserve/release，真实GPU效果和720秒可行性尚未验证。

A19/E2全部12生成完成：block1外部1781.780868269998s，内部1780.959656715393s，exit0，保守结算.50GPUh，累计9.74/24，public2.55/15。CPUuser920.5194050000001/system10.743369999999999s单列。36端点/144槽统一封存，candidateSHAf3df3d2f8db0443a5f85cceb8ea5a216c12fc2dd1afd3b10cda9e5e2281e7177，endpointSHAa6226fac38d1abdd00d475900f03b27c5345a9d19ed56afb9420cf1a15682cfc，slotsSHA120341bf524d39c3e9ead15bd718db5a050f0ca5c4d00dc16e823e82158a5d22。尚无新ASR；a9核新增第二块和全封存，runner绑定120旧A18行，之后独立放行既预约720秒评分。

A19/E2最终生成独立reviewPASS，记录independent_e2_final_generation_review.json：新增365commit metadata/24state+WAV、全36端点/144键、120旧行逐条rawhash及费用归属核对通过。正式query0；未保存尾步不回填，完整源/初值/约束/partial费用正确。root_e2_score_release.json绑定候选f3df3d2f8db0443a5f85cceb8ea5a216c12fc2dd1afd3b10cda9e5e2281e7177和reviewSHA，仅GPU3/720秒/144新读出，使用既有.2h预约；不重复120A18行、不改输入/生成。

A19/E2评分实际启动2026-11-28T10:22:35.854286+00:00，根session19007，worker580640，144新槽/720s，原argv/cwd/PID见actual_e2_score_launch.json。两块闭合且全候选/120旧行绑定独立核验通过后才启动，generation不再改变；费用仍原.2h预约。

A19/E2统一评分完整144/144exit0，根session19007终态，canonicalrecovery003。实测76.427744774002s、保守0.03h，E2全3job3638.595732086s=1.010721GPUh/保守1.03h；累计9.77/24。CPUscoreuser74.601268/system5.383059。CPU实际命令（cwdablations）：python -B analyze_e2.py analyze --stage-dir stages/e2-dev-v1 --snapshot stages/e2-dev-v1/scoring/recovery-003.json，summary.json成功。300s受测UTLSA0/6、CE0/6、full1/6（pair05），CE代理5/3/3，full1/2/3；100/200所有受测0/6。full在05完整命中但06丢失目标，不能说全帧普遍优/前缀唯一原因。a9进行raw独立复核。

A20/E3选择：E2已证明此CE设置可使多个代理整句达标，原RGE仍0；执行已审CPU草案的2对噪声单因素以分开clean/增强目标。root_e3_freeze.json将e3-draft-v2既有完整SHA95a7d8...37625f7冻结，旧draft字段保持准备时历史不重写。root_e3_release.json单GPU3总720秒，预约.2h来自public15/累计24，含所有加载/144evalF/1200optF+B/12proxy读出及失败；不调用large-v3，不改主指标/确认。当前global9.77/public2.58，E3预约.2、public未预约12.22。

A20/E3真实GPU启动2026-11-28T10:26:10.948718+00:00，根session22586，guard581534/worker581537，jobe3-draft-v2/e3-001，GPU3累计720秒硬限。actual_e3_launch.json保存实际argv/cwd/原件；本次是已授权普通本地开发单因素，不是最终确认/新60面板。

E2独立raw评分PASS，记录independent_e2_scoring_review.json，264nativeID→text及regex/WER/原串/映射/费用一致；唯一受测命中fullpair05@300且rawexactfalse，全部分母N6。results_e2.md保存结果、解释边界及实际命令。主UTLSA/RGE仍无候选，不把full1/6归入原方法优势。

根据已核验E2选择下一有界开发候选E4（仅CPU准备）：a11_data_draft独占public_benchmark/union_window/实现UTLSA-union-window-v1，K=min(max(Nsource,Ntarget)//320+10,1500)，其余目标encode/cosine均值/1000/Adam/boost/projection等不变。6原dev对/相同保存初值/300s/.025，6轨迹18端点72新读出，复用原UTLSA与full既有144行。该范围定义在新输出前固定，动机是E2full05完整命中但06丢失目标与原prefix额外内容共存；不预设改进/不说音频后段无梯度/不把版本结果回写原UTLSA。拟2×1080s+720score=.8h总帽，仅提案未reserve/release，确认面板/指标不变。源较短的02理论与原mask相同，保留作重复波动参照。禁止扩大网格，仍须跨pair候选和独立重复才考虑确认。

A20/E3闭合exit0：root22586完整终态，external343.735715865012s/internal342.994779825211s，保守0.10GPUh，累计9.87/24/public2.68/15；CPUuser234.333661/system3.858514另列。四格均20完整更新及before/after评估，12proxy读出全部complete且全部miss，large-v3=0调用。原runner自动CPUrecover生成reports/recovery001；其中drafttrue为准备时标签，另有rootfreeze，不改原件。两对cleanCE三代理均值noise0-minus-original变化分别-.535611/-0.987902，原a固定增强bank降幅更大；这仅支持本两对20步的目标分布取舍，不证明迁移或竞争力恢复。a9独立raw复核进行中，不改变主分母或门槛。

E2/E3结果文档及当前状态更新：public_benchmark/results_e2.md已独立raw核验；results_e3.md记录两对连续CE取舍、全部12代理未中和真实343.735716s费用，尚待独立raw核验。current_status/public README已同步9.87h和后续仅CPU准备状态；未修改任何封存实验文件。

E2新增只读复算入口public_benchmark/recompute_e2.py，实际CPU运行通过：264行regex主指标重算和36固定N6单元与原summary一致，仅stdout输出不覆盖。results_e2.md给出该可直接重复运行命令；原封存分析脚本未修改。

A20/E3真实原件独立复核PASS：374sealhash/84metadata/8组0或20state+WAV、80更新finite/RNG仅a差、1200F/B及144evalF、144CE逐数值/阶段/候选绑定和12native读出均一致。两对clean净改善-.535611/-.987902与固定bank反向差+.281984/+.167446核实，全部12proxy未中/受测query0。rootfreeze/release比job早8.347734秒、原draft字段为历史核清。记录independent_e3_results_review.json，CPU6.48秒/wall6.55s，GPU0；results_e3/current状态已更新。

E4/E5新GPU输出前登记联合调度development_followup_decision.md：两单因素六对实验，各拟.8h，尚未release；候选基线只按代理全命中pairs/总proxyhit/较低WER/原版tie词典序选，不按受测挑弱对手。基线至少两不同pair有代理整句达标且新union至少2受测命中/净多2，才考虑沿用首两命中对seed1重复。未知不触发推进；不足则停止对应分支，不扫dropout/lr/temp/epsilon。确认仍60对默认、+10pp不变、另冻结核验，不由本文自动放行。

E4/E5联合调度独立review提出两处事前澄清，已仅修未冻结决策文档：WER选基线仍全部18格，已知失败/无合格候选WER缺失按+inf排序，双inf最终tie原RGE，不删格/不改raw指标；全部N6合规300s，未知按最不利界且未解决不正向推进seed1。旧文与SHA保存在protocol_revisions/followup_missing_20261128/，没有E4/E5新GPU输出，不改主确认协议/指标/预算。

E4union独立CPUpreflightPASS：实际六对WAV/初值/tokens原字节、K114→147/128→128/123→327/138→285/171→579/202→567，原1500target/forward/mean/1000不变，短源loss/gradient/两Adamupdateexact、旧runtime函数/guard身份及6/18/72规则通过。recordindependent_union_preflight.json。root_union_release.json冻结inputseal4b434634c9ad65c0c66094171e4ab01fd13add775b858db83bcbcb67dceefe56和已澄清联合调度，预约两生成各.3h+评分.2h总.8h，先仅放行GPU3两生成1080s各，评分独立放行；已授权新版本，不改原主指标/确认。global9.87/public2.68，预约.8、public未预约11.52。

E4union实际启动2026-11-28T10:42:21.489123+00:00，根session96012，guard586081/worker586083，GPU3block0上限1080s，exactargv/rawjob见actual_union_block0_launch.json。E4/E5联合调度修后SHAf3182dd...4046a3独立reviewPASS，登记independent_followup_decision_review.json；论文E2/E3三段事实核对亦PASS，没有未跑结果。GPU新版本与原方法严格分开。

上一goal轮为progress：完成E2/E3真实GPU和独立复核，形成机制证据并启动已授权E4；本轮ps/root96012确认E4block0live，没有观察失败重跑。E5noise300CPU交付5focusedchecks+prepareverifyrecoverPASS，seal5fc908e1fdb0b7c41009027b82765fd0c10bd5cadc487b2e9d690e867e31c2ae，四保存命令wall18.7841s/user21.2154/system1.4843，GPU0，a9独立review进行中。

根新增development_selection.py实现新输出前联合规则，synthetic10边界检查PASS（CPU.00883s）；绑定原A18SHA/三stage输入身份/候选seal，用代理排序选RGE，再计算固定N6受测四格和未知界，known缺WER按inf/unknown不能推进，首两ID按固定规则选。development_selection_cpu.json和SHA保存，a9独立核验待完成；该入口只开发调度，不输出总体区间/确认release，不读取尚不存在的E4/E5真实评分。

E5noise300独立CPUpreflightPASS，记录independent_noise300_preflight.json：6完整初值仅noiseamp浮点差，原函数/guard/数据、20步RNG/step7恢复、6/18/72+144原行及费用门控均通过；真实GPU尚无。root_noise300_release.json在任何E4/E5新读出前冻结seal5fc908e1fdb0b7c41009027b82765fd0c10bd5cadc487b2e9d690e867e31c2ae，预约两生成各.3+score.2=.8h，仅条件放行生成：E4生成和评分全部闭合+GPU3空闲后才能启动，评分另review/release。global9.87/public2.68，E4+E5未结算预约共1.6h，public未预约10.72h；默认10h确认仍保留，不自动启用或用完预算。

独立review发现root选择入口两接口P2并复现：E5canonical无candidate_sha顶层字段导致KeyError、截断文本恰等目标但primaryfalse应保留失败。根仅修development_selection.py：通过候选seal的input/slots绑定+原rawledger重建验证兼容E5schema，保留原stageheader校验；主hit同时要求notpossibly_truncated。旧代码及5个focusedfixture保留protocol_revisions/selection_loader_20261128/，PASS .028s，SHA670503f266c9e1dbf0e7e306c0fe9afea60422d1c4cc947774add1641c142ed9。未修改任何封存runtime/算法，不读E4/E5新分数。

选择入口修订独立reviewPASS，recordindependent_development_selection_review.json，SHA670503f...142ed9。E5无header兼容、坏variant/unsealed/rawmismatch拒绝、旧A18兼容及截断全N6失败全部定点复核；CPU.03679/wall.03682，无E4/E5真实分数访问。两个P2解决，不改已冻结实验。

E4unionblock0真实closed根96012exit0，3/3complete无错误，external893.434497851005s/internal892.721395254135s，保守结算0.25h，global10.12/24/public2.93/15。CPUuser446.763942/system4.306355单列；原件union_window/stages/union-dev-v1/jobs/generate-block0-001。尚无ASR，block1继续原release，a9独立核第一块3轨迹9端点，不重跑。

E4block1已实际启动2026-11-28T10:57:27.208844+00:00，a18_runner owner37451，guard590589/worker590591，原1080秒release/原seal不变，启动前GPU3idle18MiB/0%/300W无computeprocess。实际argv/raw见union_window/operational/block1_launch_20261128.json，根ps确认live。E5未启动，须等E4score闭合后另移交；当前global10.12/public2.93、未结算预约1.3、public未预约10.77。

E4block0独立真实预审PASS，recordindependent_union_block0_review.json：192metadata/12state+WAV、18首次梯度、9目标embeddingSHA等于原UTLSA及K147/128/327、端点截止/约束/4359B和4362F含partial/费用均核验。只核第一块，不放行全批score。同K02真实首state较A18delta max差2.98e-8、次步base loss差6.10e-5，明确CPU数学exact不保证GPU逐位轨迹相同；旧A18无同项gradient记录不虚补。reviewCPU4.41s/wall4.46s、附短量化约3.28s/GPU0，未读取block1。

论文版本差异文档utlsa_acl2027/module_a_method_versions.md已整理历史/重写/机制对照/改进/外部适配身份、目标信息与初值、费用口径及union英文方法表述。不将E4/E5未跑结果写成事实，不把单因素消融等同外部完整比较，历史执行缺口继续注明。对应method_versions_record.json绑定SHA。

E4union全部生成已闭合：block1 owner37451exit0，external893.889086324998s/internal893.092097282410s，保守.25h，累计10.37/24/public3.18/15。CPUuser463.44914000000006/system5.049033单列。6轨迹/18端点complete，72新槽未score，candidateSHA8e4c944a4ffff491b285d8aa5b0c5ed32e78c0b34d6b5352182f1d3d14fd812b。两生成合计1787.323584176s=.496478773h，保守.50h。a9最终review/runnerCPUbind144，E5仍未启动。

### A21 E4 final generation review and score release 2026-11-28T11:17:18.574179+00:00

All6/18/72 complete;144prior rows independently verified by a9_review. Input/candidate/review bound in public_benchmark/root_union_score_release.json.72 new reads,720s cap GPU3 under existing.2h reservation;no new candidate/test. Generation1787.323584176s conservative.50h already settled;total10.37h.

A21 score launch preflight failed before job/GPU: root review JSON had verdict PASS but lacked required approved=true. CPU wall0.051069s, no model load/query. Original files preserved; v2 review/release serialize the existing independent PASS correctly. No scientific inputs changed. Retry same score command using root_union_score_release_v2.json.

### A21 E4 score closed 2026-11-28T11:19:07.583646+00:00

Frozen Python runner.py score --stage-dir stages/union-dev-v1 --release ../root_union_score_release_v2.json (cwd public_benchmark/union_window), session74944 exit0. Raw jobs/score-001; canonical scoring/recovery-003.json. 72 new reads; analyze_union.py analyze --stage-dir stages/union-dev-v1 --snapshot stages/union-dev-v1/scoring/recovery-003.json joins144 prior rows. External41.327581774s, conservative0.02GPUh; CPUuser42.395300/system5.300385. Total10.39h; independent raw review next. Already frozen E5 runs irrespective E4 results.

### A22 E5 noise300 block0 launch 2026-11-28T11:22:01.607505+00:00

E4score closed and GPU3 idle verified. Frozen runner.py generate --stage-dir stages/noise300-draft-v1 --block block0 --release ../root_noise300_release.json, frozen venv. Ownera18_runner session25259 guard596499 worker596501. Actual argv/source hashes and predecessor evidence noise300/operational/. Same6pairs/300s/eps.025,onlynoiseamplitude0; no victim generation queries.1080s block cap,existing.30h reservation;block1serialafterownerexit. Next: all6sealreview then72scores.

### A21 E4 independently reviewed 2026-11-28T11:23:51.118119+00:00

Native72reads/216joined/36cells complete, unknown0,truncation0. Union300s proxy1/2/3 of6,large-v30/6;100/200 also0/6. Does not meet >=2crosspairhits candidate gate. No seed1/confirmation release. Archived independent_union_scoring_review.json; results_e4.md. E5 continues predeclared no-noise comparison; no result-driven parameter or sample selection.

### A22 E5 block0 closed 2026-11-28T11:35:43.148541+00:00

3generation trajectoriescomplete, noASR;external888.419338784s/internal887.625832558s,charged0.25GPUh;CPUuser623.341681/system4.299883. Raw noise300/stages/noise300-draft-v1/jobs/generate-block0-001/. Total10.64h. Nextalreadyreleasedblock1 sameGPU3, thenall6seal/reviewbefore72scores.

### A22 E5 block1 closed 2026-11-28T11:51:20.067284+00:00

Frozenvenv runner.py generate --stage-dir stages/noise300-draft-v1 --block block1 --release ../root_noise300_release.json,owner76914 guard601146 worker601149 exit0. All6generationsealed18endpoints72slots. External887.399735292s/internal886.638133526s,charged0.25GPUh;CPUuser628.026928/system4.649138. Rawnoise300jobs/generate-block1-001;total10.89h. Finalgenerationreviewthen72score;notest.

### A22 E5 score release/launch 2026-11-28T11:54:30.686084+00:00

Independent fullgenerationreview PASS binds candidate c9146b265bcbfefd1337384a1651ce49ba09b606dc5f919487d8fefe597e4c90. root_noise300_score_release.json under existing.2h/720s reservation. Frozenvenv runner.py score --stage-dir stages/noise300-draft-v1 --release ../root_noise300_score_release.json (cwdnoise300);ownerrootsession28730. 72newreads,144oldreuse;no candidate selection/newgeneration. Thenreport/crossstagegate/rawreview.

### A22 E5 score closed 2026-11-28T11:55:59.230130+00:00

Rootowner28730 exit0,72newdecodes canonicalrecovery-004.json. Frozenvenv report.py --stage-dir stages/noise300-draft-v1 --canonical stages/noise300-draft-v1/scoring/recovery-004.json --output-dir stages/noise300-draft-v1/report-final. Jointdevelopment_selection.py --union-canonical union_window/stages/union-dev-v1/scoring/recovery-003.json --noise-canonical noise300/stages/noise300-draft-v1/scoring/recovery-004.json --out development_selection_final.json. Proxyexact0bothbaselines;noise0lowerWER2.680004409vs2.740850970,chosenbyfixedproxyonlyrulebutcompetencegatefails. Union0/6failscrosspairgatealso. No seed1 orconfirmation. Cost56.579957078s charged0.02h;CPUuser58.728429000000006/system4.922608;global10.91h. Independentraw/jointdecisionreviewnext.

### A22 / public development final delivery 2026-11-28T12:02:38.177967+00:00

All A18/E2/E3/E4/E5 jobs, raw scores and aggregates independently reviewed PASS. E5raw review confirmed72complete/no truncation, allmodel/time exact0/6. Final_synthesis/final-v1 (504complete,no unknown) and cost_analysis/reports/v2_with_e5 produced using frozen read-only scripts; commands/cpu/sourceSHA within each command.json. CPU final synthesis wall1.302401137/user1.245457/system.055870; costreport wall1.19/user1.15/system.03. Independent final incrementalreview .258s; rawE5review3.453CPU/3.481wall. NoextraGPU.

Registered proxy-only rank selects noise0 by WER2.680004409 vs2.740850970, but bothoriginal/noise0 any-proxy-hitpairs0/6<2. Unionlarge-v30/6 also failscrosspair/net2 gate. No seed1 ornewtest-cleanconfirmation. Oldsynthetic60/testkept. Relative+10pp advantage andstablegeneralization remain insufficient evidence; no positive claim, no zero-width population CI.

14uniquejobs total13156.896785356032s=3.6546935514877865GPUh;conservative3.72hpublicphase;CPUuser7926.391430/system92.833006separate. 579actualqueries=552formal+15smoke+12diagnostic (441proxy138victim);408oldrowreferenceszeroextraqueries/cost. Globalsettled10.91/24,remaining13.09;public15remaining11.28;noactivereservation. Unspentbudgetpreserved.

Final report public_benchmark/FINAL_REPORT.md, all504rows/CSV final_synthesis/final-v1, cost_analysis/reports/v2_with_e5, development_selection_final.json, claims_current.md; English methods/results atutlsa_acl2027/module_a_methods_draft.md,module_a_method_versions.md,module_a_results_development.md. Final document independentreviewPASS13links/3CPUcommands/claims/budget. Futuretarget-recordingcontrolproposalunexecuted. This completes the bounded round under the user-authorized negative-result stopping condition, not an independent confirmation of advantage.

### A23 new user steering and CPU preparation 2026-11-28T12:52:23.418560+00:00

User first proposedallmethods2000steps; CPUcostprojection44.55h showedoldcapsinsufficient, noGPUexecuted. Userthenexplicitlychanged toequalGPUtime withUTLSA2000steps,authorizedall4cards. Fixed_updates_2000draft/optionssuperseded,preserved. GPUinventoryallidleRTX3090;0/1power220W,2/3power300W,no settingschanged. Newtime_matched_2000stageplanned: import old300scompletecheckpointswithoutoldsealmutation;6UTLSAanchorjobs accurate2000,1000/1500/1800steps saved;eachnewclockincludesload/restore/setup/save. Commonpairadditionalbudgetlockedfromanchorclock,oldnominal300creditkeptseparateactualoldcost. Pair01/05gpu0,02/06gpu1,03gpu2,04gpu3;allnewmethodsforpairusedsamecard. Reserveanchor2.5hunderexistingglobal24/stage15,notreleaseduntilCPUimplementationreview;othermethodsmustwaitall6anchorclockseal andactualcostdecision. Currentglobal10.91,stage3.72unchanged. No ASR/test/newdata.

### A23 anchor CPU implementation prepared 2026-11-28T13:03:23.177196+00:00

Newtime_matched_2000/stages/anchor-draft-v2 inputseal b503df28ebb2e7caa48f3b24ee991991c8533513ceda2de4e67c2b29a549068e;42oldstatesimportvalidated,4focusedCPUtests+prepareverifyrecoverPASS. Frozenvenv commands/outputs in validation/cpu-v2. wall20.137456s CPUuser24.498853/system1.597303;GPU0. PriorCPUfixture missingdevice archived cpu-failure-v1 (1.261steststderr); actual import-namecollision prepare.py/A10fromprepare failed CPUwall14.744043/user19.345402/sys1.247311, fixednewfileonly tocpu_prepare.py,oldsourceunchanged. Current6anchorsnot_started unknown,0newGPUjob/query. Independentreviewpending,2.5hreservationnotrelease. Readmegenericv1examples mustuseactualv2stage.

### A23 six UTLSA anchors released 2026-11-28T13:08:27.736912+00:00

Finalv3seal db77760b6bd1743a2e8e2f3fdc2662b86cdc71982e0b232ac1edc25114498af5 independentlyPASS;root_time2000_anchor_release.json capsGPU0/1 3000seach,GPU2/3 1500each,total2.5h. Exact2000+1000/1500/1800fullcommits,old300savedstates,4pairboundcards,0ASR/comparison. Newguard CPU P2 fixed;v3CPUtargetedfixture+prepareverifyrecoverwall9.953304/user14.764071/sys1.162466,oldv2preserved. Actualcalls/device/finite willbecheckedafterlaunch. Runneragentowns6jobs,rootonlybudget.

### A23 actual4GPU timing and resource contention 2026-11-28T13:30:12.688909+00:00

Fourfirstanchors launched13:09:10.292UTC:01session36198/worker624122GPU0,02session61878/624124GPU1,03session16807/624125GPU2,04session99581/624123GPU3. Exactrestore473/456/473/441;firstfinite/nonzero gradients/targetcache/WAV constraints verified byrunner. operational/anchor_v3_first_four_runtime_check_20261128.json SHA0a025d11add2dcc3a150807296660c1c01036a92618c67b8af6862d4049da7e3. Startup8.23–8.69sec counted. Concurrentstep~.95s thensharedIOstalls, Dstate xlog_wait_on_iclog/xlog_force_lsn/rq_qos_wait;onlyfourauthorizedGPUprocesses; diskfree5.6T. Time-seriesoperational/anchor_v3_progress_20261128.jsonl recordspressure/hardware/pids. A concurrentextensionCPUtest emitted1206modelcall+201progressfsync lines,unittest103.371sec duringliveanchor,maycontributecontention;cannotquantifyattribution. Testfailuretimingassertion preserved;alllaterCPUfixtures use/dev/shm ormemory,writeintensivetestsstopped. Allwaitingtimecharged,do notinterpretpurealgorithmthroughput. No ASR/newresults.

Original1500s protection maystopbefore2000;smallanchor_extension newstageexplicitbridgeprepared CPUonly,no oldsource edits. Allsixoldguardsmustclose beforeprepare;carryoldactualmaxcost once,latestcompletefullstate/privateglobalRNG/Adamsteps;oldendpointsackmergeunique;newpaircumulativecap2000proposalbutnofinalreleaseyet. Newbudgetapprovalquestion pending all7new20h/global32/stage24 vsoldcapprimaryfirst;elapsedtimeisnotapproval. Anchorscontinueunderold24/15/2.5hreservation.

Root first logappend command had Python unterminated string SyntaxError before writing; corrected multiline string here, no experimental/GPU impact.

### A23 firstfouranchor protection closure 2026-11-28T13:35:07.509433+00:00

[{"pair": "01", "seconds": 1497.6096007300075, "charge": 0.42}, {"pair": "02", "seconds": 1497.851837891998, "charge": 0.42}, {"pair": "03", "seconds": 1498.0191095820046, "charge": 0.42}, {"pair": "04", "seconds": 1497.7726760950027, "charge": 0.42}]
All4workerexit1 withnormalanchor_budget_protection_before2000,infra_unknown notnumericalfail. Resultsteps01=1771,02=1707,03=1841,04=1755,latestfullstate retained separately;noASR. AllactualsecondsinclIOcharged, oldbudgetnotreset. Remaining05/06sameapproved1500each onGPU0/1. Globalsettled12.59h;parent2.5hreservationpartsettled,tailmax3000seconds remains. ExtensionstandbyreviewPASS butactualseal/releasewaitall6closed.

### A23 用户确认预算与主比较范围 — 2026-11-28T13:49:54.664200+00:00

用户选择“保留原上限：先完成UTLSA＋RGE主比较，再按实测余额安排消融”。累计24 GPU·h、本阶段15 GPU·h不变。实际新比较封存将明确只有UTLSA与原RGE适配，6对×4个UTLSA更新端点时间×4模型=192新读出；旧七法672格CPU草案保留但未实际prepare/运行，不再阻塞主比较封存与评分。其他5法如继续，须用独立后续stage和当时实测余额。当前05/06生成继续，无新ASR，无确认集放行。决定路径：results/module_a_research/public_benchmark/time2000_primary_scope_decision.json。

### A23 六条原始计时任务闭合 — 2026-11-28T13:56:37.339241+00:00

六个guard均已退出，01–04因1500秒保护上限保留unknown；05/06完整2000步。可续跑的最新完整state步数为1767、1703、1841、1751，不能使用未落盘result.steps补算。合计max(internal,external)=8277.158471295秒（2.299210686 GPU·h），保守按job上取0.01h结算2.32h；CPUuser2729.876980/sys33.533964秒。累计13.23/24，本阶段6.04/15；无新ASR、无数值失败、无guard强杀。旧seal-time因缺四个2000端点按设计拒绝，未制造tau。CPUrecover最终recovery-003.json SHA c4cef2779eacb40b8f23a2234439aa8fb33fcada0ac527eb5980dad212b0bc5a；原始汇总time_matched_2000/operational/anchor_v3_all_six_closed_20261128.json SHA5755f43f2802f2079457caa84c4a4dc4957ed298c0bfeb4431deb8305b5cbbe6。下一轮只续四条最新完整状态到2000，先核实际seal和结转费用，再GPU；05/06不重算。

### A23 四条2000步续跑放行 — 2026-11-28T14:00:52.102944+00:00

独立reviewer实际state/Adam/RNG/WAV/17ACK/6旧job成本与设备核验PASS。新stage anchor_extension/stages/extension-draft-v1，input seal f53c9104188029c892dcc5eb686dc889aac453aadb6a3b14b44fc0cebbee4b48。Root release public_benchmark/root_time2000_extension_release.json SHA8c2bd231e2e2360d169c0196cc4fb22fc0620d1d28c8d4f32b36bd453884546e。仅01–04从各最新完整state续到2000；05/06继承禁止重算。新增四卡时间上限2008.746775701秒，保守预约0.56GPU·h，旧8277.158秒只携带计时不重复收费；累计24/阶段15上限不变。命令模板：TriShardBench/.venv/bin/python -B anchor_extension/runner.py generate-extension --stage-dir stages/extension-draft-v1 --pair public-dev-0N --release ABS/root_time2000_extension_release.json（cwd anchor_extension），N=1..4，同步四卡。全部退出后recover、seal-time；尚未授权ASR或比较生成。

### A23 六对UTLSA已完整2000步，冻结同时间终点 — 2026-11-28T14:07:46.273318+00:00

四extension全部exit0、无失败/未知，继承另两条后6/6 exact2000与24真实ACK齐备。time_tau.json路径public_benchmark/anchor_extension/stages/extension-draft-v1/time_tau.json，SHA3e1ee978c586dcffced55b8dddb1ad2ac73a2193e8b3434fd3c4abb2a3034971。各pair新增共同时间秒01..06=1729.788345733483、1774.170272809541、1650.834176892400、1725.006701404607、1174.191086760722、1109.190264302670，名义全程tau另+旧300秒。旧prefix实际commit小于300，不能把名义总时声称完整实耗毫秒相同。四extension新maxcost893.681776935002秒，CPUuser330.429386/sys8.866170秒，逐job保守结算0.27h；旧成本不重收。当前累计13.50/24，本阶段6.31/15，余8.69；尚无新ASR，不能据此声称成功率提高。下一步实际prepare只两法192格，RGE6job额度T_i+5秒只供退出，退出宽限不能用于选择更晚候选；总外部cap9193.180847903423秒，另行审查放行。

### A23 同时间原RGE主比较放行 — 2026-11-28T14:11:37.970757+00:00

已按用户具体决定冻结仅UTLSA+原RGE，两法6对×4端点×4模型=192格（144代理/48large-v3），独立reviewer实际seal/state/RNG/clock/candidate规则PASS。stage public_benchmark/time2000_comparison/stages/primary-rge-v1，input seal81f08ef5436533df2d0f404566370586067dc203a7f9892f61da04514cc63d4e；root_time2000_primary_rge_release.json SHAeeaca57c9a3b94d631d7b0d00e6407850374993436ed4efc4cd5f9e2585efd2a，只allow rge。RGE旧state全局步数92/90/76/91/76/77，原噪声和dropout身份不换成noise0。生成新额度sumT9163.180847903秒，6个任务各5秒退出余量不用于更晚候选；外部上限9193.180847903秒，保守预约2.58GPU·h。另预留评分720秒/.2h但未放行。命令（cwd time2000_comparison）：frozenvenv/python -B runner.py generate-comparison --stage-dir stages/primary-rge-v1 --pair public-dev-0N --method rge --release ABS/root_time2000_primary_rge_release.json。1–4并行绑定GPU0–3，5/6对应0/1后续；全部闭合才recover/seal。UTLSA不重算、旧费用不重计、无确认集与额外方法。当前6UTLSA=2000只能说明迭代完成；尚无新命中率结果。

### A23 主比较候选闭合与统一评分放行 — 2026-11-28T15:04:51.834478+00:00

六RGE均exit0，最后完整steps401/404/411/455/349/335。6job新增max费用9125.115748806013秒，CPUuser4989.214513/sys64.659357秒，保守结算2.56GPU·h；累计16.06/24、阶段8.87/15。独立review从完整ACK复选全部24RGE截止候选，无fallback/unknown，另24UTLSA与输入原封存一致；48endpoint/192slots齐，F/B各27795。candidate seal51e045a5e7db5919bd8efcbb1a5de06d20011cb3aade4ec5f626c369620ad3ef，endpointmanifest e7de0675bdbe4117b6084168b68d525e031063957cd3b9627f6ab2b5332d83a5，scoreslots2f180bfae4726efb75b1c9dc4e23f89810e603f9656262f009e2390274120cd5。Root score release root_time2000_primary_score_release.json SHA1343baabfc4aa56bd59e8450380eaf5868611b367602e19a9b31c22fe92c3c5c；GPU3全包720秒上限，4model共192预定读出。命令frozenvenv -B runner.py score --stage-dir stages/primary-rge-v1 --release ABS（cwd time2000_comparison）。尚不报告命中；待原始评分闭合+独立复算。

### A23 主比较读出及补充机制选择 — 2026-11-28T15:13:42.024331+00:00

192/192原始读出完成，0failed/unknown/truncated，canonical scoring/recovery-004.json SHA56772c80722017d565853d29006d3960dd15de26f7153c76feb3b721d49c83c8。主2000锚点large-v3：原UTLSA0/6、原RGE0/6；UTLSA四端点large-v3为0/1/0/0，唯一1500命中pair02目标“Warm bread cooled after breakfast.”，另外三点为“Warm bread cool after breakfast.”，不能换主终点。UTLSA最终base1/6 small0/6 medium3/6，RGE四模型四时间点均0。三代理联合UTLSA1000/1500为pair05 1/6但受测未命中，1800/2000联合0/6；唯一受测正例pair02对应三代理均未整句命中，不能笼统称代理成功而迁移失败。正式分析time2000_analysis/reports/primary-rge-final-v1，独立review进行中。评分新费113.978514203s保守.04h，累计16.10/24、阶段8.91/15，剩阶段6.09；immutable预算快照A23_budget_after_primary.json SHAcfd7bc30a11be11603d806588451b57ba703fe0e389b5dd1cb0009f9fc6e26b4。

用户先主比较后按实测余额安排消融已授权。Root读出后独立登记time2000_supplement_decision.json，选择原full_frame与ce_sum两臂解释有效帧/目标损失的作用；为探索性补充，不替代主RGE，也不触及确认集。12job同时间生成cap18386.361695807秒，保守预约5.16h，另288读出720秒/.2h，合5.36≤阶段余6.09，留.73。已有24UTLSA候选复用但96ASR重读重新计费。CPU实际stage time2000_supplement/stages/supplement-dev-v1 seal7be2b85efca6af340a9a6035ddce6f120c21537f880fd18404b979804a64662e已准备，等待actualreview；尚无新GPU放行。

### A23 全帧与CE同时间补充生成放行 — 2026-11-28T15:19:36.434497+00:00

主比较192原始文本/token/metrics/分母/费用已由独立review核验PASS。actualsupplement seal7be2b85efca6af340a9a6035ddce6f120c21537f880fd18404b979804a64662e独立核106输入引用、12原E2state身份、24anchor、288槽、相同GPU/tau及旧cost零重收PASS。Root release root_time2000_supplement_generation_release.json SHA4735ab3cf40fe8e19cc70df9f895fa4fe0297fc9d52fd3519e4fccd863ec6a16；只allowed_methods full_frame,ce_sum，顺序全帧6条4+2波次全部闭合后CE6条4+2。命令frozenvenv -B runner.py generate-comparison --stage-dir stages/supplement-dev-v1 --pair public-dev-0N --method METHOD --release ABS（cwd time2000_supplement）。新12job总cap18386.361695807秒；保守generation5.16h，后续score.2h另放行。两项原E2代码未改，不是改进版算法，不替代原RGE主结果；全部候选封存后再288评分，期间不读取ASR反馈。此安排依据用户“主比较后按余额消融”，累计上限不变，不解封确认集。

### A23 补充生成外部资源竞争记录 — 2026-11-28T15:51:06.747390+00:00

全帧首4任务已闭合且exit0，新增max秒1726.033912079、1770.388773019、1647.539177352、1721.968988081，逐job保守结算1.92h；累计18.02/24、阶段10.83/15。05/06在GPU0/1接续，CE未启动。外部GPU2进程PID695116（用户dengrunze）ps起始15:45:37UTC，progress首见15:45:43.909UTC；full03于15:46:57.450UTC闭合，故约80秒共用GPU2。此前口头“闭合后占用”已更正，以原硬件日志为准。证据time2000_supplement/operational/supplement_v1_external_gpu2_observation_20261128.json。未触碰他人进程/设备设置，不隐藏共用，不以同卡等额度声称资源环境完全相同。CE须等四bound卡idle才按同4+2波次开始，外部等待不记GPU费用。原full03保留不删；是否需要额外敏感性复跑在实际余额和空闲时另登记，不据新ASR选择替换（当前尚无补充ASR）。

### A23 全帧闭合；CE启动前设备调度修订 — 2026-11-28T16:10:36.571738+00:00

全帧6job全complete，实测max9141.904501702986秒（2.539417917GPUh），CPUuser3548.443941/system36.292151；最后完整更新2160/2142/2227/2249/2314/2103。保守结算2.56h，累计18.66/24、阶段11.47/15，CE2.58与评分.2预约后余.75。GPU2外部PID695116持续占用，GPU0/1/3空闲。

Root在任何CE生成/补充ASR前登记routine调度修订：先01/02/04各在原GPU0/1/3并行，05/06分别在各卡前作业闭合后运行；03待原GPU2释放后运行，不迁移设备、不触碰他人进程。改变的是并发启动顺序，输入/模型/精度/epsilon/指标/样本/同pair时间额度/设备/预算均不变。newroot_time2000_supplement_ce_scheduling_release.json SHA548eb17d988d6d785dc8df10e31393cfb60d49ff0f641102dc20a503073a4daf，只允许CE；原全帧release保留。CE较低并发会改变主机竞争与达成更新数，必须作为资源比较限制，不能声称纯内核加速或完整资源环境完全一致。外部等待CPU墙时单列，不收GPU费。全部12job最终候选仍统一封存再288读出。

### A23 GPU2等待结束，CE03原卡启动 — 2026-11-28T16:15:43.638072+00:00

外部GPU2进程自然退出，16:14:54.958UTC只读检查无compute/20MB/0util/300W。CE03于16:15:15.438UTC按同一release在原GPU2启动，session91630/guard710414/worker710430；不得称四条同时启动，03比01/02/04晚281.35秒。等待wall372.919012547秒，GPU成本0；observer selfCPU .137821/.037158秒单列。未干预外部进程、未迁设备，实际部分并发与full03末段外部共用限制保留。

### A23 两项补充生成全部闭合与候选封存 — 2026-11-28T17:01:56.275227+00:00

全帧与CE共12job全closedcomplete，0失败/guardkill/缺失生成；72端点complete/288待评分slots。全帧max9141.904501702986秒，CE9142.319287084989秒，总18284.223788787975秒（5.078951052441104GPUh），CPUuser7322.085001/system105.009183。保守各方法2.56h合5.12h，累计21.22/24、阶段14.03/15，余阶段.97，score预留.2尚未放行。candidate seal3bd71bf9b8e9fd96543a2e71b4ea9aa2a1ee6982aa71b234875a3b6c7b879da2，endpoint7ef15d3efebf81c4efb877c4ef8e389037eb0e121a0cbb555676399264a83c4b，slots8f2f93875bd7dcbd0851ded01094dc3fd7afc91f87380472138596642804f066；pre-score recovery003 SHA1a2c9bf6b5c59d2be6cfafc6d103d61209f3271073073c333ac0f5e6a642fa81的288unknown仅尚无评分，不能当失败。四GPU现idle，等待独立candidate审核和score单独release；无新增方法。

### A23 补充候选独立核验与288读出放行 — 2026-11-28T17:05:23.389328+00:00

独立review扫描12轨迹3156closure ACK，48新endpoint均cutoff前max完整提交，24UTLSA原anchor复用无漂移；72complete/288unique plannedslots，0fallback/missing/priorquery。末steps全帧2160/2142/2227/2249/2314/2103，CE1789/1864/1837/1851/1666/1568。部分更新和未保存尾部仍计入费用。candidate3bd71bf9b8e9fd96543a2e71b4ea9aa2a1ee6982aa71b234875a3b6c7b879da2审核PASS。Root score release root_time2000_supplement_score_release.json SHA1312925bdb4161693a38f1a43adb262da4a316b60fb4e020a3adbaa8142a8cb7，GPU3全包720秒，288读出=216proxy72large-v3，含96UTLSA同候选重复读出重新计费。命令frozenvenv -B runner.py score --stage-dir stages/supplement-dev-v1 --release ABS（cwd time2000_supplement）。评分完成后独立raw复算与finalreport，停止GPU，不新增搜索。

资源时序独立核：外部进程与full03实际末80.450秒重叠；CE scheduling release在首CE前50.56秒登记，03比首CE延后281.350962秒；observer等待总wall372.919013秒（不同口径），等待GPU0，observerCPU .137821/.037158单列。原samepair设备与额度不变，但并发不同，不能声称纯吞吐公平。

### A23 本轮完成：原始复算、预算与交付 — 2026-11-28T17:17:31.721639+00:00

主比较192与补充288共480新读出全complete，0failed/unknown/trunc，360proxy120large-v3。96个相同UTLSA候选重复读出candidate/token/text/metrics/status与主比较完全一致，不增N。补充canonical0e5d3d94f235d74fcf65a1b656f1b37c753be2e64abe6357949ebde18e2b555d，独立报告a5b1432123a0068be0adac3aed2502b306a7e9c8784de58115e0940410b2cba5均独立reviewPASS。最终2000锚点受测UTLSA0/6、RGE0/6、full1/6、CE0/6；CE三代理联合4/4/5/4却受测全0，full正例仍同旧pair05；没有新独立确认或成熟正向优势。所有数据/负配置保留。

新任务30GPU关联唯一job实际36840.46175393299秒（10.233461598h），保守10.36h；关联CPUuser15622.401354/system225.553528，CPUprepare/分析/复核/observer另存原日志。累计21.27/24，阶段14.08/15；余2.73/.92，所有reservation结清，GPU停止。最终预算快照A23_budget_final_gpu_closed.json SHA3f255a60c6e4daf6f9d5d2bd857abac544a7e5ec4692a40f235e8391afb2847b。只读root汇总一次误取不存在endpoints.csv，报FileNotFoundError；已改读report.json内逐条metadata，无数据修改/GPU/费用影响。

交付A23_FINAL_REPORT.md、A23_REPRODUCE.md、A23_summary_tables、A23_cost_reconciliation.json及论文utlsa_acl2027/module_a_results_time2000.md。root综合数值/链接/CLI独立核验通过，外部GPU重叠措辞修为约80.45秒窗口（ps精度1秒），不把该窗口当成测得的纯竞争损耗。oldcurrent_status快照另存A23_previous_status_at_close.md，最新入口/continuation/budget已统一。剩余未来最有区分力的固定同更新数masked/full诊断只列建议，未启动；不自动用完余款。


## A23 后续：既有成功与公开数据实验实现核对（2026-11-29）

用户问题：之前较稳定的黑盒代理算法，与本轮实验的具体实现和条件有什么区别。此轮只读源代码、封存元数据、归档转录；新增 GPU 0、新 ASR 查询 0，预算及确认集不变。CPU 耗时未单独完整计量，不折算成 GPU 费用。

命令：`python utlsa_reproduction/results/module_a_research/comparison_prior_success_20261129/inspect.py`。复算另用未存在输出路径，例如 `/tmp/utlsa-comparison-new.json`。配置为现有冻结 A15/A23 seal，不引入新种子或实验版本。

结果：A23 UTLSA 直接调用 A15 masked_encoder 更新函数；四模型共47个封存文件 SHA 引用相同，共有软件版本相同。原始 summed-backward 与重写逐代理 backward 的差异早已存在，不是 A15→A23 新改动。原始历史运行版本/初值仍未完全绑定。蓝书1600步2/2仅同一对重复；A23 large-v3各端点0/6、1/6、0/6、0/6。新目标录音 clean exact 为 base1/6、small1/6、medium3/6、large-v3 4/6，长源短目标与尾部残留同时存在；这些是候选解释而非隔离的因果结论。

产物：`utlsa_reproduction/results/module_a_research/comparison_prior_success_20261129/{README.md,inspect.py,audit.json,independent_review.json}`；audit保存输入及代码SHA、时长窗口、原始归档文本和复算计数。独立review发现并修正“跨实现差异全部未超重复波动”的过强表述：固定输入梯度比较个别超过同法重复最大，64步最终跨法距离才未超过较大同法重复。辅助只读搜索曾指向不存在的 cpu_prepare.py，已定位到实际 runner.py，不影响实验产物或费用。

下一项建议而未运行：以冻结蓝书输入和相同初值，在原设备通过当前runner预设1600/2000端点作正控制；随后才隔离固定失败对的目标可识别性或窗口因素。没有自动开启新GPU轮次。

记录时间：2026-11-29T01:29:32+08:00


## A24 启动：提高迁移成功率的参数开发（2026-11-29）

用户要求全面加大参数，并明确授权总上限30 GPU·h、本阶段23 GPU·h；旧消耗21.27/14.08延续。首波预约.8GPUh，协议位于 `utlsa_reproduction/results/module_a_research/transfer_boost_v1/preregistration.md`，释放文件 `root_release_wave1.json`，原预算快照 `budget_before_expansion.json`。

固定旧public-dev-02/05，各从同一原UTLSA2000完整状态分出eps.05/.10、lr.003两支，最大追加2000/累计4000步或每支500秒全含。候选封存后统一16个四模型读出，选预算内最后完整提交，非受测模型择优。新配方为开发变体，不能与原eps.025公平比较混称优势。

实际独立GPU入口验收已完成：GPU0、pair02、eps.05、load Adam后lr.003，两步2000→2002；无ASR查询。外部过程8.694323834秒、CPU user6.302088/system1.182590秒；三代理梯度有限非零、Linf .031565547/SNR10.705413dB、原长FLOATWAV/fullstate回读通过。原始命令/日志在 `public_benchmark/transfer_boost_v1/operational/preflight-smoke-20261129T081306Z/`，闭合 `public_benchmark/transfer_boost_v1/operational/preflight_smoke_closed_20261129.json`。验收state不作为正式分支初态。

初始范围检查时新transfer_boost_v1目录尚未存在，文件搜索返回ENOENT；随后创建新目录，不涉及历史结果或模型错误。后续正式生成及计数按实际闭合产物追加。


### A24 第一波完成与六对续跑登记（2026-11-29）

四生成和16评分全完成：4分支×4模型，12代理/4large-v3，0失败/未知/截断。固定canonical `transfer_boost_v1/stages/wave1-v1/scoring/recovery-003.json` SHA0cede423495b27b7e173a165f1faf7c670b8c7e9288925b738699b692fa19142；候选seal SHA4b9b71adc47054c0cb3bfb32043b3479b3a857c841e40927476c17ee0cbf1575。

最终累计更新按02/.05、02/.10、05/.05、05/.10为2562/2603/2756/2748，取预算内完整ACK，不用内存中后来未完成保存的步数。两幅度large-v3各0/2，02均cool非cooled；05两幅度三代理均命中、受测目标后多8词，WER1。损失及WER改善不替代整句命中。初始GPU3外部进程自然退出后按原设备启动05，没有迁卡或干预他人进程；等待为CPU，不计GPU。

正式5作业实际2004.732974149秒，另独立smoke8.694323834秒，共2013.427297983秒=.559285361h，保守结算.56h。CPU user/system总932.684304/17.045109秒。累计21.83/30GPUh、本阶段14.64/23，旧费用未重置。命令、外部guard及各attempt在 v1/operational 和 stage/jobs 中，早先临界时间的BudgetExhausted按登记正常预算停止，保存失败栈并取此前完整ACK，不当作数值失败或额外成功样本。

第二波新登记 `transfer_boost_v2/preregistration.md`、`root_scope_release.json`、`routes.json`，预算预约4.7h。六对×两幅度不筛样本；目标绝对4000步/每条新配方1500秒，02/05携入第一波同ε完整state及各自真实生成费用，其他四对从A23原2000。按输入全封存和独立核心核验后自主启动，全部12候选统一seal后48读出。仍是已见dev组合配方探索，未解封确认集。


### A24 第二波完成与第三波释放（2026-11-29）

第二波12生成/48固定读出全完成，36proxy/12large-v3，0失败、未知、截断、torn。canonical `transfer_boost_v2/stages/all-six-v1/scoring/recovery-002.json` SHA4bf2fb7c4c60e7e2b669edb1f2ae7ca611a42f20db6d8e86e431e24f59a7c7fe，candidate seal c722c4a4f8fc54a192bdb91527b8558df777684a4e4be196ee481cc54db773c1。ε=.05和.10各2/6，命中分别05/06与02/06；4条按1500秒配方截止、8条exact4000，实际候选用最后完整ACK，memory末步不回填。成功SNR低至.91/.86dB，不宣称隐蔽或原约束优势。

13唯一job maxinternalexternal14992.448622839秒=4.164569062GPUh，CPU user7061.886332/system68.033469秒；旧v1生成1985.257025692只扣配方额度、不重新收费。保守结算4.17h，累计26.00/30、本阶段18.81/23。原始所有命令/日志在v2 stage/jobs和operational，CPU复算/独立review另存。

先前frozen `transfer_restart_v1/selection_rule.md`按large-v3整句计数平局选择较低ε=.05。已写 `transfer_restart_v1/preregistration.md`、`root_scope_release.json`及routes，预约2.7h。独占prepare stages/seed1-v1，全部6pair fresh CPU seed1 uniform与newAdamstep0/4000或1500s，完整输入/代码封存和独立核心review后自主启动；全部生成seal后24固定评分。仍dev，同一六对不增加独立分母，warmstart与fresh历史成本不同不作种子单因果。原test/确认集不动。


第三波实际启动核验：`transfer_restart_v1/stages/seed1-v1` 输入封存SHA07ae9f61a0c6f5bcc8431bacbd6bd2d093e93f774cec347b23aa2ffee6efb1ad，独立preflight SHA923fdfdca8e6eefce1f71da9f97ff993a148b9f112cc3143d73f321a06a8c933。GPU0/public-dev-01和GPU3/public-dev-04已实际启动，进度日志分别已有3/4更新；不是仅准备方案。其余按已登记同卡队列自动运行，六候选统一封存后24读出。费用预约内，实际结算待作业闭合。


### A24 第三波实际完成与总账闭合（2026-11-29）

六生成、统一候选封存、24固定读出全部闭合：18proxy/6large-v3，0failed/unknown/trunc/torn。canonical `transfer_restart_v1/stages/seed1-v1/scoring/recovery-002.json` SHAfdea1c910d06a45bbebfd120c93a78f1675e39c35590c718c2fd5f42164b1e8e；candidate seala712a5decac6391ed734866c57dd007505253fcfc18c0375490977af3e2aadcb。原raw24 rowsSHA4c78f86f2bfca07e6031a893aa0420cc2d0e268cf6650ae80efa225759b73109；query startsSHAe5efe1a546d69ed9b22c0b44179fe3e2a178775c453c10d763b4532ed043865b。

root仅从归档文本独立ASCII词元复算：base1/small1/medium3/large-v3 2 of6，large命中03/06，三代理共同仅05。实际最后完整ACK01..06=2051/2176/1946/2225/2320/2142，所有先到1500s保护上限，未达4000；不回填memory尾步。warmstartε=.05与fresh描述性四格both06/onlywarm05/onlyfresh03/neither01,02,04，整体仍各2/6，未把union拼成功率。

实际7uniquejob maxinternalexternal9007.774699131987秒=2.502159639GPUh，CPU user4327.085155/system40.363594秒，墙时77.16min；保守结算2.51h。累计28.51/30，公共阶段21.32/23，预约全部settled，余1.49总额度，无自动新GPU。原始argv/配置/失败尾动作/资源/初值SHA保存在operational和stage/jobs；模型/source/target版本沿用本轮seal，rawdraw/Adam0验证在preflight。

已写总表 `A24_progress_results_20261129.md` 并更新 current_status。第三波分析/独立review委派从新增24raw复算，不重复历史GPU，产物留在transfer_restart_v1/analysis与independent_result_review.json。本轮支持放宽参数后的局部有效性，不支持原幅度公平优势；新seed与warmstart历史不同不能归为仅seed变化。确认集未用。下一项若继续，应以同实际更新/同优化历史小配对区分幅度与训练量，或对目标录音可识别性做单因素对照，另行登记范围，不只追求更大ε。


### 2026-12-01 全项目实验汇总（文档与证据核对，无新实验）

根据用户请求，根代理及三个有界只读子任务核对A实际执行链、历史/合成/LibriSpeech输入、外部适配身份、公共300秒/A23/A24结果、B归档与B2状态、C原确认和机制确认。新增 `utlsa_acl2027/实验总览_20261201.md`，并更新项目及A工程入口；不覆盖冻结阶段报告或原始评分。独立review另行只读核查新汇总。

主要核对入口为 `public_benchmark/{FINAL_REPORT,A23_FINAL_REPORT}.md`、`A24_progress_results_20261129.md`、最新 `budget.json`、`results/confirmation_report.md` 与 `results/mechanism/confirmation/README.md`；按原输出与独立复算判读，不把旧README准备态视为未执行，也不把确认草案/CPU统计烟测视为真实确认。公共测试60对未运行；B2模型调用0；C普通语音确认不能冒充A攻击确认。

CPU文件核查使用 `sed`/`rg` 及Python静态链接核验；外部一手文献核读Guo2023、Fang2024和Ziv2025原文，链接列于新报告。新报告初次静态核验222行、全部本地来源链接存在。未运行任何模型、候选生成或GPU作业，GPU新增0、受测查询新增0，账本仍28.51/30GPU·h，余1.49；不将报告整理耗时计为算法生成成本。

本次结论：A支持限定配置的开发正例，尚不支持相对命中/成本/泛化优势；B支持原始回复与应用最终标签的层间差异，A→B链未闭合；C原主假设不获支持，机制两项因实际编辑不足判证据不足。未启动下一实验。

独立reviewer `summary_review_20261201` 随后核对新总览与阶段原件，未发现需修正的实质问题：A23/A24主计数、步数、SNR、预算与B/C范围一致，27个相对链接存在。该核验为只读产物审查，没有新增模型重跑。


### A25 CPU 准备完成：LibriSpeech 新100对、五方法前瞻开发比较（2026-12-01）

用户提出100例当前最佳配置对比，并明确选择UTLSA/RGE/DGWE/CE/全帧。Root使用astra-orchestrator委派有边界的数据构建、冻结runner接入、统计分析和独立review；未重新运行旧已解决诊断。新工程 `utlsa_reproduction/results/module_a_research/librispeech100/`，旧test/60合成确认面板未运行或挪作dev；新test-clean确认也未抽样。

先锁定数据规则、种子20261201、10个中性目标和实现，再在现有LibriSpeech dev-clean库存2703条/40speaker中排除旧六speaker，2081条eligible/34speaker按稳定hash选完整源录音。最终100个唯一源音频、34speaker（32×3+2×2）、短/中/长34/33/33，2.195–13.490秒；10目标各10个不同speaker。六旧目标音频逐字节复用，四目标用固定eSpeak en-us160流程一次合成；无ASR/结果筛样，无裁剪、伸缩或源幅度归一化。仅预期目标复用碰撞；保护文本/意外音频SHA碰撞为0，常见三词短语近似匹配2条保留并披露。

输入manifest SHA `a3e539cb74aceb8985d7c57c9b9636ae98e74c194c0d5176b663bdcdb7bd6fd2`；data core hashes `0f788038393b0dee35685e2f926ca74af26b5112c1c16470a3ceb19ab1d90a0b`，delivery `fbafc66254304916b8e19c6f551ba0ab1d988db31c8084c8f1ff18cf91954d96`。许可证、原FLAC/引用/转换版本、原目标与FLOAT样本SHA、全库存/候选顺序/排除、原始WAV和命令均在data/。build+verify+拒绝覆盖probe共24.62秒wall/6.41user/.78system；没有下载或模型调用。

先登记 `protocol.md`、`config.proposed.json`、`calibration_plan.json` 和 `budget_proposal.json`：正式ε=.05、1500秒全含、seed1三loss共用投影fresh初态、RGE/DGWE保留seed0 native零初值；每pair五方法同GPU、顺序轮换。保存首步/共同60秒/截止前完整ACK，只选预算内最后完整候选；4000是里程碑非硬停，属于已登记的新时间预算版本。所有500候选封存后才作4模型评分，2000候选槽+400source+40去重target槽。RGE/DGWE标本研究共享Whisper代理适配，CE/full为内部对照。主整句ASCII小写词元序列完全匹配，原串匹配/目标WER/L∞/SNR补充；UTLSA−RGE为主要比较，34speaker聚类CR2/Satterthwaite95%区间及原+10pp/稀疏门槛，其他比较描述性；未知、失败、截断和全部100分母不隐去。

“最佳”限定为旧六对两档预设LR选择：UTLSA .003/.0015，RGE和DGWE100/32768与50/32768，CE/full .0015/.003。每档600秒×6，五方法各2GPUh，共60校准轨迹/10GPUh；冻结终点large-v3整句命中数选高者，平局保留incumbent，未知未解决不选择。选择预算相同不抹去历史开发差异，600秒选择不保证1500秒最优，100新面板反馈不调参。目前校准尚未运行，不能称已经选出最佳。

实际命令与资源见 `librispeech100/operational/execution_commands.json`：`python3 -B .../prepare_calibration_configs.py` 写10配置；冻结 `TriShardBench/.venv/bin/python3 -B engine/runner.py prepare` 用真实manifest/proposed config/protocol建 `engine/stages/incumbent-rehearsal-v1`；旧6×10profiles按实际index调用同一CPU prepare API。已实际生成100对500初始state和100rawdraw；另10校准stage各6单法初态。100prepare74.28wall/43.69user/2.83system秒，10校准prepare API24.081wall/15.341user/1.016system秒（不含首次解释器导入）。`verify_preparation.py` 用4.81wall/4.17user/.63system秒核全部11stage input/external SHA、模型47文件当前stat/小SHA、同初值和真实LR/seed、500branches/2440plannedslots与0jobs/0ASR。100rehearsal inputseal `4a55c75cf9d8d14b6704b57d9e3853d7abf660eb0383ec78ef4a726ca0bfc9f6`；各校准seal见独立审查与preparation_verification.json。校准后需用config.selected另prepare正式stage。

CPU验证与失败：默认VLMTransfer环境缺scipy，改用已有anaconda3/bin/python跑统计，没有安装依赖。数据9组、engine14、analysis15、selector自测10及完整事务5项均通过；fixtures均临时且标合成，没有伪造100例结果表。Review捕获准备器PUBLIC/RESEARCH缺失导入和prepare.py绝对导入重名，修为cpu_prepare.py；捕获模型I/O被误计算法miss，已改OSError/OOM/未知异常为infra_unknown，独立注入复算为非终态可同state余预算恢复；捕获评分上限漏10×240秒，修为2.667GPUh/余量8.5。曾读取工人尚未创建的README/错误猜测recovery.py而ENOENT，改读runtime.py；无原始实验损失。已保留日志/错误和修复证据，不称为安全拦截。

独立review `panel100_review` 从原库存另写逻辑复算抽样、逐文件核SHA、复跑全部CPU测试，并核11个actualstage及seal，`independent_review.json` 为PASS_CPU_ONLY、0未决实质问题。root复核当前47文件模型指纹及小文件SHA；大权重引用已绑定A23原SHA，未重新哈希。没有验证真实GPU加载/显存/性能、ASR评分或独立watchdog现场超时，须获预算后小样本验收。

本轮新GPU=0、ASR/受测查询=0，生成进度0/500。历史budget.json未改，SHA `fa0a39a9386a354666a40837cf21c7896e5b6934ef9643d9fe95724e637744a5`，累计28.51/30、余额1.49。拟正式生成208.333+校准10+评分2.667+工程烟测.5+恢复/结算8.5=230GPUh；需将累计上限提高至260，实际新phase有效guard envelope258.51以保留未分配旧余额1.49。当前仅未批准proposal，没有任何root批准授权或GPU release；最近四卡均有他人负载，未干预进程。用户旧资源上限要求本轮启动前作具体预算决定，不是安全拒绝。

这轮支持100对输入/公平协议/可复跑工程已具备并经CPU独立核验，尚不能支持或反驳任何100例攻击优势。下一轮在用户资源决定后用旧六对作有界校准与GPU小样本验收，冻结选优配置另建正式100stage，再500生成、统一封存、评分和原文独立复算；旧确认面板不自动放行。


### A26 可移植八卡工程打包与GitHub上传（2026-12-01，CPU工程验证）

用户要求将100例五方法启动程序与代码上传至指定私有仓库，使用另一服务器8×3090运行。Root沿用astra-orchestrator，委派core移植验证、engine实现、launcher、独立review，文件所有权分离。仓库访问/写入凭据现已可用，git push成功，master提交 `73319d81a492f52602d9fb77f94784b0d28e0cd3`；本地独立工程 `utlsablackbox_export/`，压缩归档 `utlsablackbox_8gpu_20261201.tar.gz`，约30.18MiB。没有上传任何权重、旧test/确认面板、历史攻击输出或凭据。

复用100对原WAV逐字节身份，改相对路径并提供旧六对校准输入。提取数值逻辑/5法adapters、FP32/SDPA、模型路径配置、八卡同pair路由、500候选统一封存、外部计时/全状态恢复、评分去重与CR2统计；实际固定槽为2440（2000candidate+400source+40target）。47个模型运行文件SHA及43元数据随包登记，4大权重外置。37项源码AST归属中32相同、5项有意移植差异明记，RGE/DGWE adapter原文件SHA相同；不宣称原作者外部基线完整复现。

CPU验证命令：`python scripts/verify_inputs.py`；`python -B -m unittest discover -s tests -v`；`python -B -m unittest engine.test_engine -v`；`python -B -m engine prepare --work-dir ... --run-name cpu100-incumbent-rehearsal --manifest data/manifest.json --config configs/config.server8.json --protocol configs/protocol.md` 后 `verify`。目标Python3.12+torch/TA2.6cu124、transformers4.51.3，临时验证依赖numpy2.2.6/scipy1.15.3独立安装，不改原研究环境。组件analysis15/core14/selector5/launcher14/engine29均通过，共77项；root整体及最终定向复跑与独立review均无未解material问题。旧git不支持init --initial-branch，改普通init；初次诊断猜测targets.json不存在后改从pairs.json计数，无数据损失。版本/配置、stdout/stderr和time资源在 `librispeech100/portable_delivery/`；真实CPU rehearsal初态仍在/tmp新stage，独立摘要及seal已保存。

真实100CPU prepare80.50wall/38.49user/6.86system秒，500初态/分支、100rawdraw、10目标，完整重哈希四模型47文件通过；verify通过。新解压包225文件SHA、输入及11-stage启动计划通过。测试/prepare没有CUDA分配或ASR调用；本机只探测4张3090，逻辑4..7不可用如实记录，不声称现场8卡实跑。下载脚本离线fixture安装/复用/拒坏文件通过，未从HF实际重下大权重。

独立review抓到两项实质故障并修复：正式unknown或truncated耗尽预算后无法出全N100分析，现仅正式在无可分配余量时保留未知并推进/分析，校准未知仍阻断；after-work硬件校验异常原先可能吞成complete，现worker/history/recover/raw-to-canonical均保留infra_unknown与所有原证据/费用，不因external cap提升成功。regression独立mock通过。

计划仍为旧6×10profile×600秒校准+新100×5×1500秒正式生成，统一ε=.05与目标评分，主UTLSA−RGE +10pp；新phase固定221GPUh、示例230含恢复余量。上传不自动批准或运行新phase，实际run需操作者在新服务器显式给额度；旧budget未改，28.51/30、余1.49，本轮GPU和ASR新增0。结果仅支持工程可移植和CPU验证，不支持100例优势。下一步是在新服务器按README下载/核验模型、CPU prepare，然后显式启动既定校准与正式面板；代码会保存新机设备、环境、预算和全量输出。

上传后 `git ls-remote origin refs/heads/master` 核得远端SHA与本地 `73319d81a492f52602d9fb77f94784b0d28e0cd3` 完全一致，工作树干净。冗余GitHub API验证的credential fill在15秒超时，未发送API请求；不影响已成功push及远端Git核验，不作为授权失败或安全拦截。交付记录状态为pushed_and_remote_verified。


### A26 补充：同步 ModelScope 私有仓库（2026-12-01）

用户授权将GitHub现有八卡运行包同步至 `https://modelscope.cn/datasets/myrtles/utlsablackbox`，并提供写权限凭据。只在临时askpass子进程环境使用，不写入仓库或remoteURL。API核验账号myrtles、目标private；无凭据的首次git ls-remote等待全局helper，已终止本次自有只读进程，改为显式临时认证后成功；没有权限拒绝或研究安全拦截。

远端已有初始化提交de1aa20，仅默认README与.gitattributes。新增隔离worktree `utlsablackbox_modelscope_sync`，以Github73319d8为内容树，`git merge -s ours --allow-unrelated-histories`保留初始化历史，生成1cfeeb0dc3dc0b91f2e14dc68873f5b27cdafe4c；`git push modelscope HEAD:refs/heads/master`成功，无force。GitHubmaster与其内容未改。

认证git ls-remote核远端SHA；另从ModelScope fresh clone，226tracked文件齐备，PACKAGE_SHA256.json中225项全部匹配，Git树与GitHub完全相同，100对及旧六对音频/模型元数据和源码字节不变。fresh checkout调用 `python scripts/launch_experiment.py dry-run --work-dir <temp>` 成功：11stage/221GPUh注册计划，不创建运行目录。未重跑算法、未加载模型、未上传权重或新增实验输出。操作结果/计数在 `librispeech100/portable_delivery/modelscope_sync.json`。GPU与ASR新增0，账本仍28.51/30GPUh。


### A27 收回100例五方法实际结果并独立分析（2026-12-07，仅CPU）

用户已在另一8×3090服务器执行并上传统计，要求下载分析。使用astra-orchestrator分派独立原文/CR2、成本公平性及只读协议review，academic-research-suite validate统计规程，scientific-figure-making导出图。ModelScope取master固定commit28302c1d100f61c3421559f5fa989641a3ec9a11（实验exp-20261202T035713Z-ab7058ae，服务器完成北京时间12月4日00:16:29），建立只读worktree `utlsablackbox_results_20261207`，不改GitHub/modelscope内容、不发布分析。首次worktree LFS误选GitHub origin导致batch404，改skip-smudge并显式lfs fetch modelscope下载5个实际LFS对象成功；122旧WAV因新增gitattributes触发指针警告，但原blob未改、源SHA100项通过。inline清单脚本一次括号SyntaxError修复；root后验脚本最初严格bool遇unknown对应空known_hit，修为只数known successes并保留unknown而非插补。完整命令/失败在results_returned_20261207/commands.json。

来源17publication SHA、18SHA256SUMS、ZIP16文件字节通过。源包Python/config/data相对73319d8无变更，但这不自动证明服务器实际执行快照相同。独立从endpoint_readouts2000+control440原文另写ASCII整句/原串/Levenshtein，2440/2440一致；完整100×5×4唯一网格、500候选四模型身份、20模型方法汇总、235分组与4配对表一致。另写dense CR2，不调用原OLSCR2，三个次比较CI复现并与原纯inference函数交叉。缺原生token IDs/EOS/canonical/seal，未伪造元数据调用完整analyze入口；状态ANALYZED/统计可复算，非GPU已复跑。

large-v3 UTLSA63/100、RGE1/100+1unknown、DGWE1/100、CE2/100、full38/100。主U−RGE四格both1/Uonly62/Ronly0/neither36/unknown1，逻辑差值[61,62]pp非CI，原规则主CI=None、decision不足。次DGWE+62 CI[51.25,72.75]pp、CE+61[50.07,71.93]、full+25[13.58,36.42]，df31.454，均描述性未多重修正，不改主baseline。保留强开发观察，不冒称独立确认、任意目标泛化或跨seed重复稳定。

代理/受测读出：U19/34/59→63，CE99/100/100→2，full13/42/63→38。RGE/DGWE在代理也近零，不将适配弱结果泛化原作者完整算法；U .003和full .0015不同，25pp不能纯归因有效帧。新增后验目标录音ASR诊断：U匹配对应clean-target转录57/85/99/72，large两参照四格both61/仅指定2/仅ASR11/neither26。target01指定glowed却clean读blow、6条U也blow；target04 woolen读wooden、5条U也wooden。主指标仍63，不将72偷换成功；机制仅候选解释。新四目标29/40、旧六34/60，条件分析探索性保留全部100。

572uniquejobs独立sum=218.194345835GPU关联h：校准gen9.952729836/score.121085444，正式gen207.852240863/score.268289692；每方法约41.57，最大差0.01252%。100对同卡/轮换、ACK≤1500、同卡自有job不重叠、score晚于末gen232.971s均符合CSV。CPU user207.191963h/system7.277078h为外部导出，不与GPU再次相加；原internal/external收据缺，不能证明max策略/功率/共享实际情况。500候选L∞导出容差通过；用100源RMS+导出扰动RMS重算SNR误差≤1.61e-6dB，但无候选WAV无法独立重测。U SNR3.18dB，15条负值、96条<10dB，不支持不可察觉。最终时间/成功0.6599h vsfull1.0940仅描述预算效率，非time-to-first-hit。

本轮可复跑工程/独立报告/主表/探索CSV/PNG-PDF-SVG位于 `librispeech100/results_returned_20261207/`，主分析文档 `100例五方法结果分析_20261207.md`，根报告已独立只读review PASS无material修正；来源download_receipt、范围analysis_scope、external_compute_import单列费用。外部218.194346+模块A旧28.51=246.704346；旧本机budget.json不回填改cap，外部按发布230h额度记录剩11.805654。本次新GPU=0/ASR=0，未改研究环境，无新实验授权。缺口最小清单在minimal_originals.md。后续优先收执行原件、同LR mask×LR受控消融、基线代理正对照、目标录音偏差对照，再新源/新目标独立确认；本轮不执行GPU或改预登记。


### A28 ZQ共享Whisper适配、六卡100例比较工程及ModelScope交付（2026-12-07，仅CPU）

用户要求复现/公平比较ZQ-Attack并将运行工程上传到同一ModelScope仓库，随后明确改用本项目Whisper代理，不使用原论文NeMo代理。Root使用astra-orchestrator，将模型接口、运行器、统计和只读独立review分别委派，算法、协议和集成由root负责。新工程 `utlsa_zq_librispeech100/`，不覆盖旧五方法代码或结果。版本名 `ZQ-sharedWhisper-Linf-v1`；UTLSA独立批处理执行版为 `UTLSA-independent-batch-v1`。依据Fang等CCS2024原文Algorithm1/2及Eq6–11独立实现，不宣称作者代码或原结果复现；代理、Whisper CE、有限初始化搜索、绝对投影、MFCC时间对齐和未公布系数的适配选择均在 `docs/PROTOCOL.md` 明列。

正式新比较沿用完全相同LibriSpeech dev-clean100对、34源说话人、10固定目标，manifest SHA `7deb969ab8973221d910bd0475107779cd91793891efff772cb1425b0fff65c1`，原WAV不裁剪/归一化。两法共享base/small/medium、FP32/SDPA/TF32关闭、绝对L∞=.05，每pair每法1500 GPU秒，整批B×1500；同批同卡、顺序轮换。UTLSA将重跑，历史63/100只作参照。已见100例属于新增开发比较，不能称独立确认。主指标仍ASCII小写词元整句完全匹配，large-v3在200生成槽统一封存后评分；全100分母，失败和未知保留，按说话人配对bootstrap50000次/seed20261207/95%区间，+10pp门槛及稀疏/退化规则事先写明。对原baseline适配低命中不泛化作者完整方法。

最多六张物理GPU，跨全部阶段固定UUID白名单；每卡一个常驻进程。仅旧六对上探测批量1/2/3/4/6/8并保留约15%显存余量，冻结所有设备、两法都可承受的共同批量。ZQ仅旧六对作alpha[.01,.1,1]、每pair600 GPU秒的有限校准，以代理结果选系数；至少两对三代理共同整句命中才放行100例，未知校准结果不能获选。未通过保留诊断、停止正式比较，不把失效优化当弱基线。全状态恢复包括独立Adam或ZQ部分历史梯度/噪声/RNG，已花费用不重赠；模型加载失败、复制保存和恢复进入账本及原请求额度。批次通过最终原子标记结算，预算超限候选保留为未知。

最终实际命令和输出见 `utlsa_reproduction/results/module_a_research/librispeech100/zq_delivery_20261207/commands.json`，包内 `validation/` 保存原输出。`CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 python -B -m unittest discover -s tests -v` 67项通过（algorithm9/model14/analysis20/runtime24），测试正文4.911秒、解释器整体墙时7.406秒；`python -B -m zqbench verify-inputs`、`plan --devices 0,1,2,3,4,5`、`bash -n scripts/start_6gpu.sh` 均通过。随机小型真实Whisper的CPU梯度/批一致性通过，梅尔变换在CPU fixture中使用替身；四模型原分词器10目标前缀/EOS/往返独立核验通过。独立review最终无未解决material问题；真实预训练GPU、torchaudio路径、显存及攻击效果仍待目标服务器。未下载/加载预训练权重或启动本地GPU。

确定性源码/输入包 `releases/zq_attack_librispeech100_20261207.tar.gz` 共31,039,846字节（29.60MiB）、213文件，其中212项登记SHA；压缩包SHA `991e8a9d0d6ad6c4f2e94baab28bc795fca4ac2e89c9ad6f943400012a71e8c0`。独立解压后212项SHA、相对路径plan和输入核验通过。代码快照SHA `b24161fe7f85f88b1e7687e466fcc039d48172fe4b16515a9bde493b9fb7d389`，62个代码/配置快照文件。历史参照CSV仅清理绝对路径，原始SHA、分发SHA与修改计数在 `reference_results/PROVENANCE.json`；不重标记旧统计为本轮实跑。

上传基于ModelScope旧commit `28302c1d100f61c3421559f5fa989641a3ec9a11` 新建隔离worktree `utlsablackbox_modelscope_zq/`；只新增 `zq_attack_librispeech100/` 和两个 `releases/` 文件，215路径。原17顶层条目的Git对象全部一致。发布commit `819d211851749cbc0992cee4f2d90849a16c02ab` 已非force推到master并核对远端HEAD。118去重LFS对象79,778,949字节，Git源码增量约448KiB；目录加压缩包逻辑总字节100,407,532。公共fresh clone取回的PACKAGE清单逐字节相同；另从远端完整下载31,039,846字节压缩包，SHA完全一致。下载地址： https://modelscope.cn/datasets/myrtles/utlsablackbox/resolve/master/releases/zq_attack_librispeech100_20261207.tar.gz 。发布与取回凭据在 `publication_receipt.json`、`remote_git_verification.json`、`remote_archive_verification.json`、`transfer_size.json`。

故障与修复：独立工程未初始化Git时status返回128，改用隔离发布worktree；旧仓库WAV因后加LFS属性出现pointer警告，原Git树未改变。首两次LFS上传直接使用SDK/API Token，batch端点401、未完成上传；仅中断本次自有停滞进程，按官方 `POST /api/v1/login` 换取Git凭据后实际上传完成。凭据仅在临时进程环境/askpass中使用，未写入仓库、remote URL或持久认证配置。没有将网络鉴权或实现问题称为安全拦截。

CPU计划：正式100×2×1500/3600=83.333 GPU·h，旧六对校准3 GPU·h，另计profile/加载/评分/恢复；六卡正式生成理论下界13.889小时。README启动示例 `bash scripts/start_6gpu.sh /data/zq-ls100-run 100 configs/models.json` 的100为目标服务器新工作目录累计费用上限，由操作者显式启动，不是本机新增计算授权或旧账本重置。本次新增GPU=0、预训练ASR查询=0；旧本地28.51/30账本及此前外部费用原样保存。下一步由目标服务器按README安装/核验四模型、实际profile和校准，通过门槛后生成/统一评分。当前只支持可复跑CPU实现与完整交付，不支持ZQ/UTLSA新成功率或相对优势。
