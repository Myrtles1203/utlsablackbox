# 当前进度与下一步

截至 2026-12-07，五方法 100 对外部实验已返回统计并完成独立复算；新增共享 Whisper 的 ZQ 比较包已交付 ModelScope，完成 67 项 CPU 测试，尚无该新包的真实 GPU 运行或成功率。本次工作为文档整理与发布，新增 GPU=0，新增预训练 ASR 查询=0。

本仓库保存统一说明、小表和历史 Markdown；代码、音频与运行归档见 [ModelScope](https://modelscope.cn/datasets/myrtles/utlsablackbox)。复现入口、数据 SHA、产物清单与费用口径见[复现、数据与文件导航](06_reproduction_and_data.md)。

## 状态表

| 工作项 | 截至日期状态 | 已有证据与剩余边界 |
|---|---|---|
| 旧六对开发实验 A24 | **已完成** | fresh seed1、ε=.05 为 2/6，六对均为已见开发数据；旧本机累计 28.51 GPU·h |
| 外部 100 对五方法生成与评分 | **已完成，返回统计** | large-v3：UTLSA 63/100，全帧 38/100，CE 2/100，DGWE 1/100，RGE 1/100 另 1 未知；未在本机重跑 |
| 返回统计的来源与文字复算 | **已完成** | 固定提交与发布文件 SHA 通过；2440 条原文指标、完整网格、汇总和次比较区间独立复算一致 |
| 五方法实际执行链、波形和未知读出 | **待确认** | 目前为 `statistics_only`；缺候选 WAV、native token IDs/EOS、原始 seals/config、执行快照及计时凭据 |
| 五方法预定主比较的正式判读 | **待确认** | RGE 的 `ls100-dev-005` 在 large-v3 未知；主 CI 按原规则不计算，正式判读为证据不足；+61 至 +62pp 仅为逻辑范围 |
| 目标录音识别偏差探索诊断 | **已完成统计诊断** | UTLSA 与对应模型干净目标 ASR 转录匹配 57/85/99/72；主目标文字仍为 19/34/59/63，因果尚待受控实验 |
| UTLSA–ZQ 新比较工程与交付 | **已完成 CPU 验证及交付** | `ZQ-sharedWhisper-Linf-v1` 与 `UTLSA-independent-batch-v1`；67 项 CPU 测试通过，交付提交 `819d211851749cbc0992cee4f2d90849a16c02ab` |
| 新包真实模型、显存探测与 ZQ 校准 | **未运行** | 尚未验证真实 CUDA/torchaudio 路径、共同批量、学习率和“三代理至少两对整句命中”门槛 |
| 新包 100 对两方法生成、封存与评分 | **未运行** | UTLSA 须在同一新运行重跑；历史 63/100 不替代新结果，无 ZQ 成功率或相对优势结论 |
| 同 LR 有效帧/全帧受控消融 | **未运行** | 既有 UTLSA lr=.003、全帧 lr=.0015；+25pp 不能单独归因为帧选择 |
| RGE/DGWE 优化正对照、目标录音替换对照 | **未运行** | 代理近零与目标录音识别偏差已有诊断信号，尚未完成受控验证 |
| 新源、新目标上的独立确认 | **未运行** | 现有 100 对已见；旧确认/test 划分未变，本次未放行或启动新确认面板 |

依据：[当前进度原记录](../archive/utlsa_reproduction/results/module_a_research/current_status.md)、[五方法完整分析](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/100例五方法结果分析_20261207.md)、[ZQ CPU 验证](../archive/utlsa_zq_librispeech100/VALIDATION.md)和[日志 A27/A28](../archive/utlsa_acl2027/results/experiment_log.md)。`current_status.md` 中 2026-12-01 的 CPU 准备完成、尚无 GPU 生成等说明是历史快照，五方法结果状态以 2026-12-07 的 A27 为准；A28 描述的是另一个尚未运行 GPU 的新增比较。

## 当前结果支持到哪里

UTLSA 的 63/100 是固定 10 目标、34 名源说话人、单次冻结候选及 large-v3 上的较强开发观察。全帧次比较差值为 +25pp，描述性 95% CI 为 [13.58,36.42]pp；该区间未作多重比较修正，不能替换原 RGE 主比较，也不能证明有效帧组件的独立因果效果。

RGE/DGWE 在代理上也接近零，当前结果只能比较本研究的适配配置，其优化有效性仍需正对照。UTLSA 平均 SNR 3.18 dB，15 条负 SNR、96 条低于 10 dB，不能据此主张不可察觉。目标录音识别偏差是后验解释候选，不能把以目标 ASR 转录为参照的 72/100 替换预定文字指标的 63/100。

新增 ZQ 比较复用完全相同的 100 对、34 名源说话人和 10 个固定目标。它仍为已见面板上的开发比较；CPU 验证不提供真实攻击效果，也不使本研究适配变为 ZQ 作者结果复现。原论文保留项和迁移差异见[新协议](../archive/utlsa_zq_librispeech100/docs/PROTOCOL.md)。

## 已执行费用与未执行计划

| 部分 | 数值与状态 |
|---|---|
| 旧模块 A 本机账本 | 已执行 28.51/30 GPU·h，余 1.49；保留历史账本 |
| 外部五方法账目 | 已执行 218.194346 GPU 关联 h；单列导入，其新增 230h 额度余 11.805654h |
| 两部分历史费用之和 | 246.704346 GPU 关联 h；不把它们合并为旧 30h 预算内的执行 |
| ZQ 新阶段 | 未执行；正式生成计划 83.333 GPU·h，旧六对校准 3 GPU·h，显存探测/加载/评分/失败恢复另计 |
| 新包 README 的 100h 示例 | 新工作目录跨全部阶段的累计上限示例；不是实际费用、自动新预算或旧账清零 |
| 回收分析、新包 CPU 交付与本次文档工作 | 新 GPU=0，新增预训练 ASR 查询=0 |

外部费用由 572 个导出 job 复算，原始 internal/external 计时、设备与共享状态凭据待补。CPU user/system 与 GPU 关联时间分列。当前文档整理不会启动实验、变更既定预算或改变确认划分。

## 下一步的优先顺序

1. **先建立 ZQ 的真实优化有效性。** 在目标服务器核验实际四模型 SHA，仅用旧六对探测所有指定设备、两方法均可承受的共同批量，并执行固定 `alpha=[0.01,0.1,1]` 校准。全阶段最多六张物理 GPU；至少两对各自在全部三个代理上整句命中才进入正式 100 对。未过门槛时保留诊断、停止正式比较，先定位实现或优化问题；任何修改另建版本，不能利用这 100 对挑系数或把失败校准当作 UTLSA 优势。
2. **收回五方法未知读出与最小执行原件。** 优先补 RGE `ls100-dev-005` 的原生 token IDs/EOS、截断/unknown 原因和对应 raw readout；同时绑定 config/selection、正式与校准 seals、代码环境摘要及逐 job 计时。按[最小原件清单](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/minimal_originals.md)核验，不要求先搬回全部中间状态。新的推理或解码诊断另建版本，不以事后重建凭据替代原件，不回改原主比较规则。
3. **做同 LR 的有效帧受控消融。** 在开发数据上预先固定源–目标、初始张量、时间额度和候选规则，以有效帧/全帧×LR 的 2×2 配对设计区分帧选择与学习率贡献，包含既有强弱目标；不能只挑 UTLSA 独有成功样本。
4. **补足基线与目标录音对照。** 验证 RGE/DGWE 能在可核实设置下有效优化代理；另固定源、文字、seed 和预算，仅更换目标录音，检验 `glowed→blow`、`woolen→wooden` 等偏差是否随录音改变。两项均须先冻结判读规则，保留失败和全部分母。
5. **最后进入独立确认。** 在开发比较、优化正对照与机制消融成熟后，按既有确认划分另行冻结未用于当前选择的新源和新目标。保留整句主指标、+10pp 门槛、未知和完整分母；若需新的未知处理推断，须在新确认数据揭示前登记。当前 100 对及看过受测反馈的目标录音继续标为开发数据。

以上为后续工作顺序；本次没有执行其中的 GPU 项目。正式 UTLSA–ZQ 比较通过校准后须在同一新运行中完成两法生成、200 请求统一封存及离线评分；新结果回来后再更新本页状态，不沿用旧 63/100 填充新表。

## 核对入口

- [新包 README](../archive/utlsa_zq_librispeech100/README.md)：目标服务器入口、共同批量、恢复和产物。
- [ZQ 适配与分析协议](../archive/utlsa_zq_librispeech100/docs/PROTOCOL.md)：适配选择、代理门槛、说话人配对 bootstrap 和 +10pp 判读。
- [五方法返回结果 README](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/README.md)：统计、成本与探索诊断导航。
- [五方法完整中文分析](../archive/utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/100例五方法结果分析_20261207.md)：主/次比较、未知、音质与受控实验建议。
- [实验日志 A27/A28](../archive/utlsa_acl2027/results/experiment_log.md)：结果回收与新包交付的时序和验证范围。
