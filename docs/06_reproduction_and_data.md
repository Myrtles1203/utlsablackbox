# 复现、数据与文件导航

截至 2026-12-07。本 GitHub 仓库集中保存研究说明、可核对的小表和历史 Markdown；运行代码、输入音频与运行归档在 [ModelScope](https://modelscope.cn/datasets/myrtles/utlsablackbox)。`archive/` 用于追溯当时记录，实际运行请进入 ModelScope 对应工程目录。最新状态见[进度与下一步](08_progress_and_next_steps.md)。

## 从哪里开始

| 目的 | 阅读入口 | 代码或数据位置 |
|---|---|---|
| 运行新增 UTLSA–ZQ 开发比较 | [新包 README](../archive/utlsa_zq_librispeech100/README.md)、[适配与统计协议](../archive/utlsa_zq_librispeech100/docs/PROTOCOL.md) | ModelScope 的 `zq_attack_librispeech100/`，启动脚本为 `scripts/start_6gpu.sh` |
| 核对新包已经验证什么 | [CPU 验证记录](../archive/utlsa_zq_librispeech100/VALIDATION.md) | 新包的 `validation/` 与 `PACKAGE_SHA256.json` |
| 查看五方法已返回结果 | [返回结果导航](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/README.md)、[完整中文分析](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/100例五方法结果分析_20261207.md) | ModelScope 实验 `exp-20261202T035713Z-ab7058ae` 的 `statistics/` |
| 复算五方法的发布文字与成本表 | 上述中文分析末尾的复跑命令 | 原研究工作区的 `results_returned_20261207/independent/`、`cost/`、`analyze_returned.py`；本仓库的 Markdown 归档不包含这些运行脚本 |
| 补齐原始执行链 | [最小原件清单](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/minimal_originals.md) | 原服务器的正式及校准 stage、原生读出、逐 job 凭据与最终候选 |
| 追溯结果回收与 ZQ 交付 | [实验日志 A27/A28](../archive/utlsa_acl2027/results/experiment_log.md) | A27 为五方法结果回收，A28 为新增 ZQ 包交付 |

历史 Markdown 中可能保留当时的工作区路径和准备态说明；跨目录的原始脚本、音频、JSON、图片等请按对应运行归档查找，不能由 Markdown 本身替代。

## 新 ZQ 包的版本与取回核验

2026-12-07 记录的交付提交为 `819d211851749cbc0992cee4f2d90849a16c02ab`。可下载[独立压缩包](https://modelscope.cn/datasets/myrtles/utlsablackbox/resolve/master/releases/zq_attack_librispeech100_20261207.tar.gz)，解压后的工程目录为 `zq_attack_librispeech100/`。

| 项目 | 已登记值 |
|---|---|
| 归档文件 | `releases/zq_attack_librispeech100_20261207.tar.gz` |
| 压缩包大小 | 31,039,846 字节，约 29.60 MiB |
| 归档内容 | 213 个文件，其中 212 项登记在包内 SHA 清单 |
| ZQ 版本 | `ZQ-sharedWhisper-Linf-v1` |
| UTLSA 执行版本 | `UTLSA-independent-batch-v1` |

压缩包 SHA-256：

```text
991e8a9d0d6ad6c4f2e94baab28bc795fca4ac2e89c9ad6f943400012a71e8c0
```

取回后先核对压缩包摘要，再按 `PACKAGE_SHA256.json` 核对解压内容。A28 已记录独立解压核验、远端提交核验和实际下载压缩包后的相同 SHA；本次文档整理没有再次下载或运行实验。下载地址使用 `master`，记录版本时仍须保留交付提交与压缩包摘要。

该包依据论文独立实现 ZQ，并按用户要求适配到共享 Whisper 代理；它不代表作者代码或原论文结果复现。代理、转录损失、绝对 L∞ 约束、有限初始化搜索、MFCC 对齐和未公布系数的选择，见[适配协议](../archive/utlsa_zq_librispeech100/docs/PROTOCOL.md)。

## 输入数据及其身份

| 项目 | 内容与边界 |
|---|---|
| 正式输入 | 完全沿用五方法实验的 100 个 LibriSpeech dev-clean 源–目标对 |
| 源录音 | 100 个不同的完整录音，34 名源说话人；保持原波形，不裁剪、拉伸或归一化 |
| 固定目标 | 10 个英文目标，每目标 10 对；前六个目标沿用旧开发目标，目标不是全部未见 |
| 时长 | 2.195–13.490 秒，短/中/长分别 34/33/33 对 |
| 校准输入 | 原有六对，仅用于开发校准；源说话人与正式 34 人隔离，不计入正式 100 分母 |
| 输入格式 | 包内单声道 16 kHz FLOAT WAV；100 个源文件和 10 个目标文件保持原字节 SHA |
| 统计身份 | 100 对不等于 100 名独立说话人；方法按 `pair_id` 配对，区间按源说话人聚类 |

新包中的数据路径为 `data/manifest.json`、`data/source_audio/`、`data/target_audio/float16k/` 和 `data/calibration/manifest.json`。输入摘要保存在 `data/INPUT_SHA256.json`，既有核验记录为 `validation/inputs.json`。正式 manifest SHA-256 为：

```text
7deb969ab8973221d910bd0475107779cd91793891efff772cb1425b0fff65c1
```

五方法回收分析也核对了 100 个源文件 SHA。新包输入核验已检查源/目标字节身份、100 对、34 名说话人、10 个目标以及与旧六对的源说话人隔离。输入一致只能绑定数据，不能替代模型、实际候选或执行链核验。

## 新包的复核与运行入口

在已具备[包内 README](../archive/utlsa_zq_librispeech100/README.md)所列环境的服务器上，从 `zq_attack_librispeech100/` 执行以下 CPU 检查。环境安装和模型路径配置以包内说明为准。

```bash
python -B -m zqbench verify-inputs
CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 python -B -m unittest discover -s tests -v
python -B -m zqbench plan --devices 0,1,2,3,4,5
bash -n scripts/start_6gpu.sh
```

已留存的最终记录为 **67 项 CPU 测试通过**：算法 9、模型 14、分析 20、运行器 24。随机小型真实 Whisper 的 CPU 前向/梯度、分批一致性、恢复与统计逻辑已测；测试中的梅尔变换使用替身。真实预训练权重、torchaudio/CUDA 路径、目标服务器显存和攻击效果尚待实际验证，不能由 CPU 测试推出新成功率。

正式运行前还须使用 `python scripts/verify_models.py --models-config configs/models.json` 核对四模型实际权重 SHA。之后的文件大小/修改时间缓存检查与首次真实重哈希须分别记录。

以下是已发布的目标服务器 GPU 启动示例，本次文档整理未执行它：

```bash
bash scripts/start_6gpu.sh /data/zq-ls100-run 100 configs/models.json
```

`100` 是**这个新工作目录跨全部阶段累计的 GPU·h 上限示例**，包含显存探测、校准、生成、加载、评分、失败与恢复。它不是每个阶段各有 100，也不是本次自动获准的新计算额度；它不重置旧本机或外部五方法账本。

两方法共享冻结的 Whisper base/small/medium，使用 FP32、SDPA 并关闭 TF32；保留原波形，采用相同的绝对 L∞ ε=0.05 约束，每请求选一个候选。启动流程为输入/计划核验 → 旧六对显存探测 → ZQ 有限校准 → 两方法 100 对生成 → 全部 200 个请求结局统一封存 → 四模型评分 → 文本统计。关键条件为：

- 全阶段最多六张不同物理 GPU，首轮固定 UUID 白名单，每卡一个常驻进程。
- 仅旧六对上探测批量 1/2/3/4/6/8，保留约 15% 显存余量，冻结所有指定设备、两方法均可承受的共同批量；同批同卡，方法顺序轮换。
- ZQ 仅旧六对校准 `alpha=[0.01,0.1,1]`，每对每档 600 GPU 秒。未知读出不能获选；至少两对分别在全部三个代理上整句命中，才放行正式比较。未通过时保留诊断并停止正式生成。
- 每对每方法额度为 1500 GPU 秒；批量为 B 时，每方法有 B×1500 批卡秒。例如 B=4 对应 6000 秒，再按请求分摊；并行卡时相加计费。
- large-v3 仅在全部生成结局封存后评分，不参与校准、初始化或候选选择。UTLSA 在本轮重跑；旧 63/100 仅作历史参照。

新比较的主指标为完整小写 `[a-z0-9]+` 词序列完全匹配，保留每方法全部 100 个请求及命中/未中/未知。主比较为 UTLSA−ZQ，预定按说话人整簇配对 bootstrap 50,000 次、seed 20261207，报告 95% percentile 区间并对照 +10pp 门槛；存在主终点未知、少于 10 名说话人包含不一致配对或区间退化时，按协议报告证据不足，不给主 CI 结论。这是新包协议，与历史五方法的 CR2 规则分别保留。

| ZQ 新阶段计划 | GPU·h |
|---|---:|
| 100 对×2 方法×1500 秒正式生成 | 83.333 |
| 旧六对×3 档×600 秒校准 | 3 |
| 显存探测、加载、评分、失败与恢复 | 另按实际账本计入同一累计上限 |

六卡仅正式生成的理想墙时下界约 13.889 小时，不能作为全流程实测耗时。中断后用同一命令、同一目录续跑，保留原已耗时间与剩余额度；改变算法、代码、模型或设备白名单时另建版本与工作目录，并保留旧记录。

## 新运行应保留哪些产物

| 相对新工作目录的路径 | 用途 |
|---|---|
| `run_plan.json`、`memory_profile.json`、`calibration.json` | 请求计划、共同批量、学习率选择与代理门槛 |
| `checkpoints/`、`jobs/` | 完整恢复状态、事件、stdout/stderr、失败与资源凭据 |
| `candidates/{method}/{pair_id}/` | 真实 FLOAT WAV、SHA、扰动指标和失败状态 |
| `candidate_seal.json` | 200 个请求结局的统一封存及候选身份 |
| `scoring/rows.jsonl` | 原始转录、原生 token IDs、截断/缺失状态和候选 SHA |
| `budget_ledger.json` | 物理 GPU 卡时累计；CPU user/system 单列 |
| `analysis/` | 全分母结果、配对四格、分组、SNR/L∞、成本及判读 |

回传时至少保留上表的计划、显存/校准记录、候选、封存、评分、分析、jobs 和预算账本。仅统计 CSV 无法重新核对真实波形约束、截断判定与完整执行链。

## 五方法结果目前能复算到哪一层

五方法来源固定为 ModelScope 提交 `28302c1d100f61c3421559f5fa989641a3ec9a11`、实验 `exp-20261202T035713Z-ab7058ae`。已取回实际 LFS 统计内容；17 项 publication SHA、18 项 SHA256SUMS 和 ZIP 内 16 项字节均匹配。2000 条候选读出与 440 条干净对照的文字指标共 **2440/2440** 独立复算一致，汇总、配对表与三个次比较 CR2 区间也一致。

当前上传范围为 `statistics_only`。候选 WAV、原生 token IDs/EOS、canonical recovery JSON、实际 seals、运行配置/模型环境和原始计时凭据仍缺失。因此当前判定为：发布文字与统计可复算，完整 GPU/ASR 执行链仅部分可核验；没有在本机重跑模型。

RGE 的 large-v3 唯一未知为 `ls100-dev-005`。UTLSA−RGE 的 +61 至 +62 个百分点是未知值的逻辑范围，不能标为置信区间；按原协议不计算主 CI，正式 +10pp 门槛判读仍为证据不足。UTLSA−全帧的 +25pp 及描述性 95% CI [13.58,36.42]pp 使用各自选出的学习率（.003 与 .0015），不能直接归因为有效帧组件。统计规则、全 100 分母与未知状态须保留，详见[原分析](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/100例五方法结果分析_20261207.md)。

补原件按[最小清单](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/minimal_originals.md)推进：实验/预算/校准选择索引，正式及十个校准 stage 的配置与 seals，原生读出及 unknown 原因，572 个 job 的计时/失败/硬件凭据，实际运行代码与环境摘要，以及最终候选音频。先收这些原件即可继续核验，无须先搬回全部中间检查点。不得以重建 token IDs、重写 seals 或事后时间戳替代当时原件；新的推理诊断另建版本。

## 费用与结论边界

| 账目 | 已执行费用或状态 | 解释 |
|---|---|---|
| 模块 A 旧本机账本 | 28.51/30 GPU·h，余 1.49 | 历史预算原件保留，不因换仓库或新包清零 |
| 外部服务器五方法 | 218.194346 GPU 关联 h | 从 572 个导出 job 单列导入；按其新增 230h 额度余 11.805654h，原始计时凭据仍待补齐 |
| 上述两部分合计 | 246.704346 GPU 关联 h | 仅为两部分历史费用之和，不是把全项目套进旧 30h 上限 |
| 新 ZQ 包验证、回收分析及本次文档整理 | 新 GPU=0，新增预训练 ASR 查询=0 | 83.333+3+其他仍是计划，100h 启动示例不是已耗费用 |

外部 CPU user/system 时间单列，不再次加到 GPU 关联时间中。已见的 100 对只能支持固定目标上的开发比较；复用它进行 ZQ 比较也不会变为独立确认。新包尚无 UTLSA/ZQ 新成功率。五方法的适配基线代理优化有效性、同 LR 帧消融、跨种子与新目标确认仍未完成；UTLSA 平均 SNR 3.18 dB 也不支持不可察觉性主张。
