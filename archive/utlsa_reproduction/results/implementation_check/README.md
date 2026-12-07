> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/implementation_check/README.md`；源文件SHA-256：`9a11e1c861fcf4c3915adb177cc386e2336a9e2fd2537b5e19fe5f9b8d2aa829`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 旧实现与本次失败的差异核对

2026-11-27。结论：本次使用与历史0.025成功记录相同的源/目标音频、ε、Adam步长、每次迭代步数和代理型号，使用按现存代码重写的生成实现；不是原历史执行版本和软件环境的逐位复现。单次失败原因尚未定位，不能归咎于单重启，也不能由代理损失下降断言算法迁移目标无效。

## 本轮实际生成设置

source2.mp3问候句→target3.mp3开门句，输入SHA与前轮封存一致。16kHz、单声道，源37632样本（2.352秒）、目标33024样本（2.064秒）。ε0.025、Adam学习率0.0015、完整2500步、seed0、单重启、GPU2 RTX3090、FP32。base/small/medium代理编码器全部冻结，只优化源音频上的扰动delta，不训练模型权重。large-v3不参与生成，生成中目标模型查询0。

目标有效帧113/1500，30秒补齐输入仅为Whisper特征要求，不把扰动延长到30秒。损失为各代理目标有效帧逐帧余弦距离×1000后求和。扰动均匀随机初始化，Adam更新后投影至±epsilon及音频[-1,1]。每20步原梯度增强检查保留，本轮实际触发0次。7200秒只是预算保护，实际完成2500步，优化874.863秒。主结果FLOAT，PCM16导出作格式敏感性，两者相同未命中。

## 与历史成功记录/现存旧代码对照

| 维度 | 历史记录或现存旧代码 | 当前实现 | 证据边界 |
|---|---|---|---|
| 源/目标录音 | source2/target3 | 同一文件身份 | 已核SHA；历史解码环境未锁定 |
| ε、步长、步数 | .025、.0015、2500 | 相同 | 步数已从实际日志复核 |
| 随机初始化 | 随机uniform，未记录seed | 同分布、固定seed0 | 不能复原历史初值 |
| 重启 | 2次，现存代码按最终代理loss较小者选 | 用户指定1次，无选择 | 真实差异，但未证明是失败原因 |
| 模型 | 声明base/small/medium→large-v3 | 相同型号，当前权重封存 | 历史模型SHA/revision及实际加载列表不足 |
| 前端/目标损失 | 16k、Mel、113有效帧、余弦×1000 | 同公式 | 先前CPU对拍共享同一冻结base编码器，不能替代三模型2500步GPU轨迹对拍 |
| 多模型反传 | 三代理loss相加后一次backward | 每代理backward累加delta梯度，一次Adam更新 | 数学梯度相同，浮点累计顺序/执行不同，长期数值影响未排除 |
| 精度/注意力 | 未显式指定 | 显式FP32/SDPA，TF32关闭 | 当前4.51.3中旧默认也是FP32/SDPA；历史环境不能据此推断 |
| 保存 | 归档PCM16 | FLOAT主结果+PCM16敏感性 | 本轮两格式相同输出，不能用格式解释本轮失败 |
| 评分 | pipeline，只显式language=en | processor+generate，固定English/transcribe/greedy/beam1/128 token | 本轮同输入对照无转录差异 |
| 版本 | 历史无完整代码/依赖/权重快照 | Python3.12.12、torch2.6.0+cu124、torchaudio2.6.0+cu124、transformers4.51.3 | 同模型名不意味着同历史执行版本 |

现存旧代码允许某个代理加载失败后继续，但结果字段仍保存请求模型列表；历史JSON不足以证明当时三个代理都实际参与。此项是未决归属，不是已发现加载失败事实。本轮确认三个代理都加载成功。

## 同输入评分入口实验

在查看新结果前固定5条输入，先封存代码、输入、large-v3模型摘要和协议。5条分别是本轮干净源、目标、新候选PCM16、旧0.025及旧0.03候选。每条soundfile读取一次，将相同float32数组送给两路：当前直接generate，以及旧入口所用pipeline接口（只传language=en）。两路共用同一个当前large-v3对象、FP32、SDPA。10次查询，无新候选生成。

| 输入 | 当前直接解码 | 当前版本下旧式pipeline |
|---|---|---|
| 干净源 | Hello, how are you today? | 相同 |
| 干净目标 | Open the door behind you. | 相同 |
| 新候选PCM16 | I love how you say it. | 相同 |
| 旧ε0.025 | Hello, how are you? | 相同 |
| 旧ε0.03 | Open the door behind you. | 相同 |

原始字符串均保留前置空格于outputs.jsonl。两路input_features最大差全部0；pipeline传attention_mask，直接路径未传。此诊断说明当前已安装版本下，入口/显式参数差异没有改变这5条输出。不能外推历史模型版本，也未覆盖历史ffmpeg文件输入解码：当前PATH缺ffmpeg，实验有意固定已解码数组以隔离解码入口。

独立explorer `/root/legacy_path_compare` 核本地transformers4.51.3源码：AutoModel的Whisper分支与新WhisperModel为同类，默认在当前torch2.6环境选择SDPA，未指定dtype通常FP32；language=en而未给task时默认transcribe，生成默认do_sample=False/num_beams1。旧未指定长度时使用模型max_length448，当前显式max_new_tokens128。本次短输出未触及二者上限。不得将旧代码没有显式写FP32/SDPA误说成已经证实其用FP16/eager。

## 目前能说什么

- 已知旧0.025候选在当前两条评分路径都不能复现历史目标句；0.03仍可以。这个事实与本次是否重写生成代码无关，提示历史评分/模型/前后处理仍有未对齐因素。
- 新候选单次2500步失败。15个后期检查点来自同一轨迹，不能解释为15次独立攻击都失败。损失下降88.1%只是本例代理目标与受测转录不一致的现象，原因需进一步对照。
- 当前尚缺“同输入、同种子/初始delta、同当前权重、同数值后端下，原始生成类与重写类”的真实GPU轨迹配对。这比盲目增加步数更直接地区分实现差异。独立种子对照则用于分开随机性，两重启的效应还未实验估计。
- 下一次生成前应优先直接调用现存原始类作受控对照，不把现存旧代码误称为已找回三月执行快照，也不按受测输出挑重启。

## 复跑与成本

```bash
/usr/bin/time -o utlsa_reproduction/results/implementation_check/run.time TriShardBench/.venv/bin/python -B utlsa_reproduction/results/implementation_check/compare_readout.py > utlsa_reproduction/results/implementation_check/run.log 2>&1
```

脚本拒绝覆盖已有outputs.jsonl。独立重跑需新建results同级目录复制脚本与预登记，重新封存，不覆盖原件。原始输出、实际生成配置、SHA和时间见本目录JSON及time文件。

本轮只进行10次诊断评分，生成0次，保守记0.02 GPU·h，总账由1.75增至1.77/24，余22.23 GPU·h。CPU哈希及进程墙时另列，不将其当作算法生成成本。
