> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/README.md`；源文件SHA-256：`95a93552ccc02cdf47b79a1d13bae93412566dfe9ea4ee2648a54b8325c28e72`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# LibriSpeech 100 对、五方法配对实验

## 2026-12-07：实际100例结果已收回

[最新中文分析](results_returned_20261207/100例五方法结果分析_20261207.md)：large-v3 UTLSA63、full38、CE2、DGWE1、RGE1+1未知（各全100）。2440文字指标及全部汇总独立复算一致；原主比较因未知CI未算，保留开发观察与独立确认边界。外部本轮218.194346GPU关联h，本次仅CPU下载/复算，未启动新模型。下文为12月1日准备态记录，实际执行以新分析为准。

本目录从现有模块 A 继续推进新实验。用户已选择 **UTLSA、RGE、DGWE、CE、全帧**。100 对输入已在 CPU 构建并封存；GPU 生成与评分尚未启动，不能把准备态的缺失行记为实测失败。

本轮为新源录音的前瞻开发比较，使用 LibriSpeech **dev-clean**。旧 test、旧合成 60 对确认面板和未抽样的 test-clean 确认方案保持原用途。研究输出仅为本地冻结 ASR 的转录。

## 输入和公平性

| 项目 | 登记设置 |
|---|---|
| 源录音 | 100 个完整录音，34 位说话人；排除旧六对的全部说话人 |
| 时长 | 短/中/长各 34/33/33，实际 2.195–13.490 秒 |
| 目标 | 10 个固定普通英语句，每句配 10 位不同说话人；6 句复用旧开发目标、4 句新生成 |
| 代理 | 冻结 Whisper base / small / medium |
| 受测模型 | 冻结 Whisper large-v3；正式生成和候选选择不读取其反馈 |
| 扰动 | 所有方法同一 L∞ 上限 ε=0.05；同时报告实测 L∞ 与 SNR |
| 每对每方法 | 一次 fresh 初始化，1500 秒全含生成上限；相同 pair 固定在同一 GPU |
| 候选 | 截止前最后一个完整提交的候选，不按受测转录择优；4000 步只是记录里程碑 |
| 结果 | 500 条生成轨迹；2000 次候选模型读出 + 440 次去重干净对照读出 |
| 主指标 | 小写 `[a-z0-9]+` 词元序列整句完全匹配；原串匹配与目标 WER 为补充 |
| 主比较 | UTLSA − RGE；按说话人聚类的 CR2/Satterthwaite 95% 区间，+10 个百分点门槛 |

RGE/DGWE 是使用共享 Whisper 代理的本研究适配，不能声称原作者协议复现。CE 和全帧是内部对照。当前没有充分证据证明各方法全局最优，也没有已经成立的相对成功率优势。ε=0.05 的可听性边界须结合 SNR 报告。

## 参数选择

旧六对上为每种方法安排两档学习率、每档每对 600 秒，共 **60 条校准轨迹 / 10 GPU·h**。按冻结的 large-v3 终点整句命中数选择，平局保留 incumbent；未知输出未解决前不能选择。五方法本轮选择预算相同，但历史开发投入并不相同。

| 方法 | incumbent 学习率 | alternative |
|---|---:|---:|
| UTLSA | .003 | .0015 |
| RGE | 100/32768 | 50/32768 |
| DGWE | 100/32768 | 50/32768 |
| CE | .0015 | .003 |
| 全帧 | .0015 | .003 |

三种 loss 方法使用相同保存的 seed1 初始扰动并投影，分别建立各自学习率的 Adam step0；RGE/DGWE 保留 native 零初始化、seed0 和已登记集合参数。选择结果只称“两档旧开发候选中的最优”，600 秒选择未必是 1500 秒的最优。新 100 对输出不用于调参或筛样。

## 资源决定

旧累计账本为 **28.51 / 30 GPU·h，余 1.49**。正式生成预算为 `100×5×1500/3600 = 208.333 GPU·h`，加校准 10、评分 2.667（正式 7200 秒＋十个校准各 240 秒）、工程烟测 .5、失败恢复与结算余量 8.5，**提议本轮最多 230 GPU·h、累计上限提高至 260 GPU·h**。这目前只是 `approved=false` 的提案，没有修改旧预算或签发 GPU release。

四卡持续可用时，纯校准与正式生成的理想墙时约 **54.6 小时**；另有排队、评分、校验与恢复时间。并行设备时间相加，四卡不会把 GPU·h 费用除以四。空闲设备状态须在实际启动前检查。

## 文件和复跑

- [protocol.md](protocol.md)：完整主指标、失败处理、候选和统计规则。
- [data/README.md](data/README.md)：真实输入、选择、碰撞、哈希、许可证和 CPU 执行记录。
- [config.proposed.json](config.proposed.json)：校准前配置；不是运行 release。
- [calibration_plan.json](calibration_plan.json)、prepare_calibration_configs.py（原件未收录：`prepare_calibration_configs.py`）：只使用旧六对的选择矩阵。
- select_configuration.py（原件未收录：`select_configuration.py`）：从封存原文重新计分并选择配置，核验源/目标、输入 seal 和候选 seal。
- [engine/README.md](engine/README.md)：CPU prepare/verify、受预算约束的生成/恢复/封存/评分入口。
- [analysis/README.md](analysis/README.md)：从实际原始转录独立计分与全分母分析；没有真实读出时拒绝生成结果表。

从项目工作区根目录可先运行以下 CPU 操作；第二条写入新目录，已存在时拒绝覆盖：

```bash
python3 -B utlsa_reproduction/results/module_a_research/librispeech100/select_configuration.py --self-test
python3 -B utlsa_reproduction/results/module_a_research/librispeech100/prepare_calibration_configs.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 $WORKSPACE/anaconda3/bin/python -B -m unittest discover -s utlsa_reproduction/results/module_a_research/librispeech100/analysis -p 'test_*.py' -v
```

真正完成校准后，将 `calibration/configs-v1/index.template.json` 另存为实际 index，填每个已闭合 stage 的真实 `scoring/recovery-NNN.json` 路径，再运行：

```bash
python3 -B utlsa_reproduction/results/module_a_research/librispeech100/select_configuration.py --index /ABS/actual-calibration-index.json --out /ABS/new-selection-directory
```

正式 stage 必须使用产生的 `config.selected.json`，重新 CPU prepare、独立核验并封存。当前未运行校准，因此不存在 `config.selected.json` 或 100 例实测结果。CPU rehearsal 的 incumbent 配置不能冒充已选最优配置，也不能直接转为正式 GPU release。

## 本轮实际准备与核验

`engine/stages/incumbent-rehearsal-v1` 已实际准备100对、500个初始完整state和100个raw draw；10个 `calibration-*-v1` stage各有6对单方法初态。所有输入seal与外部依赖SHA、47文件模型缓存当前指纹/小文件SHA、实际学习率与初值、路由及预定读出数已通过CPU集成核验。没有任何stage job或ASR查询。

[独立审查](independent_review.json) 无未决实质缺陷：数据9组、执行器14项、统计15项、选择器10项及完整事务5项检查通过。修正了准备器导入/名称冲突、基础设施故障误计算法失败和评分预算少计。GPU/CUDA实际加载、真实读出及watchdog超时尚待预算批准后的小样本验收。

实际100对prepare为74.28秒wall、43.69秒user、2.83秒system；十个校准stage API准备为24.081秒wall、15.341秒user、1.016秒system（该API计时不含首次解释器导入）；全部11stage集成verify为4.81秒wall、4.17秒user、.63秒system。CPU数据构建、各组测试及独立复核耗时分别保留，不混入算法GPU生成成本。

[完整命令与失败记录](operational/execution_commands.json) · [实际集成核验](operational/preparation_verification.json)。实现与协议均可审阅，新增预算尚未获批；正式生成进度为 **0 / 500**。
