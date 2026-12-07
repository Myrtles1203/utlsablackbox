> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/rge_adapter/protocol.md`；源文件SHA-256：`179a3467f2d93b7437972b4cdc435a92c56be92125add156cdb984c1ab753967`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# RGE-sharedWhisper-v1 / DGWE-sharedWhisper-v1

2026-11-28。本文登记两个**共享代理适配版本**。它们保留 Guo 等论文的输入平滑、梯度归一化、逐代理动量和集合方向策略，统一为本项目冻结的 Whisper base/small/medium 与目标文字 DecoderCE。它们不是原 DeepSpeech–Kaldi–Lingvo 系统逐操作复现，效果只代表本文完整适配条件。CPU 验证不能代替真实代理优化或迁移结果。

代码范围仅本目录；不导入 `upstream/` 证据源码，不修改旧 `attack.py`。适配器不加载模型、不读写音频、不调用在线 ASR、不做受测模型解码，也不负责预算或候选评分。runner 决定设备、目标设置、计时、状态持久化及最后完整候选规则。

## 来源与可追溯性

- 论文：[Towards the transferable audio adversarial attack via ensemble methods, Cybersecurity 2023](https://link.springer.com/article/10.1186/s42400-023-00175-8)，重点为公式 1、2、8–11 与 RGE/DGWE 算法段落。公式 8 为输入 dropout 后加均匀噪声、求和多个梯度；公式 9 为 mean(abs) 归一化；公式 10 为动量；公式 11 为负梯度范数指数权重，论文指定 sigma=1。
- 作者固定版本：[Ensenmbleattack.py, commit 41ef4d5d9310eb20a2cf40b8347b2b20f3264d97](https://github.com/sveapp/transferability_ensemble/blob/41ef4d5d9310eb20a2cf40b8347b2b20f3264d97/Ensenmbleattack.py)。原始字节保存在 `upstream/Ensenmbleattack.py`，SHA-256 为 `8cc2fbbb6da9e28c31687effacda0a55e5fac1c11fe299e1184795092e5f62bf`。
- 为核对实际输入变换、符号、步幅和优化器，另封存同 commit 的 `kaldi/ori_yuxuangf.py`、`attack.py`、`generate_imperceptible_adv.py`、`README.md`、仓库 Apache-2.0 `LICENSE`，并保留 `DeepSpeech/LICENSE`。每份原始字节均经 Git tree 的 blob SHA-1 核对，文件 SHA-256、原始 URL、字节数和许可证在 `upstream/source_manifest.json`。
- 本地复用接口：`dev_mechanism/v2/experiment.py::Objectives.loss(name, "decoder_ce", waveform)`。核读文件 SHA-256：`3cf3e185f5ed8a8e45b78bee8f61dd3470244aa49673ae95a2b97b24bb619721`。其特征前端来自旧 `attack.py::EncoderSurrogate.features`；最终使用完整 Whisper 解码器的 teacher-forcing loss，并已乘 `1000.0`。适配器不再乘一次，不重新实现 tokenizer 或 mel。

仓库级许可证与第三方组件许可分别保留；封存旧程序是证据用途，适配器仅依赖现有 PyTorch。旧程序包含 argparse、环境修改、TensorFlow 模型和云模块导入，因此不能为了核验而直接导入运行。

## 固定算法

设源波形为 x，当前扰动为 delta，代理 k 属于按序 `("base", "small", "medium")` 的三个模型。初始 `delta=0`，每代理历史方向 `h_k=0`，Adam 一阶、二阶状态均为零。源波形是归一化幅度 `[-1,1]` 的单条 `[1,N]` 浮点张量，16 kHz/时长由 runner 核验。

每个完整更新严格执行以下流程。

1. 对 j=1,...,5，依次对全部三个代理采样独立逐样本 Bernoulli mask M，keep probability 为 0.5；再采样独立 `u ~ U(-A,A)`，`A=4000/32768=0.1220703125`。输入为 `M*(x+delta)+u`，没有除以 keep probability，也没有额外 clamp 变换输入。该噪声只用于求梯度，不写入候选波形。
2. 求最小化目标 `L_k=1000*DecoderCE_k` 及 `g_kj=dL_k(M*(x+delta)+u)/d(delta)`。gradient 必须穿过整个变换，因而包含乘 M 的链式因子；不能把已变换输入当作扰动叶节点后直接使用该输入梯度。模型保持 eval，input dropout 由适配器显式完成。
3. 对每代理求 `s_k=sum_j(g_kj)`，再求 `q_k=s_k/mean(abs(s_k))`。mean 是单条完整波形全部采样点的平均。不是各次梯度先归一化，也不是除 L2 norm。累积和保留源 dtype；归一化分母和除法使用 float64，再回到源 dtype。
4. 分母恰为零时 `q_k=0`，登记该代理。历史方向仍按 `h_k=1.0*h_k+q_k` 更新，不重置、不随机补梯度。非有限 loss、梯度、归一化值或状态使本次尝试失败，不能把 NaN 静默置零。
5. RGE：完成全部 15 次梯度后，均匀抽一个索引 r，取 `g=h_r`。诊断 weights 是该次采用方向的一位权重；另给均匀抽样概率。DGWE：在上述动量方向上求 `w_k=softmax_k(-||h_k||_2)`，取 `g=sum_k(w_k*h_k)`。norm 与 softmax 为 float64，sigma 固定 1；没有增添温度超参。所有 norm 有限时，softmax 等价于原指数归一化，并避免所有 exp 同时下溢。零方向按 norm=0 的原公式参与权重；全部零方向给均匀权重，不跳过本轮 15 次计算。
6. 对共享扰动执行标准偏差校正 Adam **下降**，输入为 `sign(g)`，lr=`100/32768=0.0030517578125`，betas=`(0.9,0.999)`，eps=`1e-8`，标准 Adam 计数 t 从 1 开始：`m=.9*m+.1*sign(g)`；`v=.999*v+.001*sign(g)^2`；`delta_raw=delta-lr*(m/(1-.9^t))/(sqrt(v/(1-.999^t))+eps)`。这是共享标准 Adam，不采用旧 Kaldi 的 `+ceil` 更新。当前 `sign(g)=0` 时仍允许已有 Adam 一阶状态继续衰减并产生更新，不额外清零历史。
7. 投影至两个约束的交集：`lower=max(-.025,-1-x)`，`upper=min(.025,1-x)`，`delta=clip(delta_raw,lower,upper)`；候选为 `clip(x+delta,-1,1)`。不放大梯度、不按代理 loss 早停、不选历史最佳候选，不使用受测输出。

一个完成的更新必为三代理 **各五次 loss 和五次 waveform backward**，总计 15/15。RGE 抽中一个方向不会省略其他代理计算。每次只保留一个模型的计算图，`torch.autograd.grad` 只向扰动求导，不写入模型参数的 `.grad`。loss 诊断为这 15 个变换输入的更新前 loss，按代理平均后求和；不能将它解释为干净候选的更新后 CE 或代理命中。

## 原组件、适配组件与变更理由

| 原文/固定源码组件 | 本地组件 | 来源及变更理由 |
|---|---|---|
| DeepSpeech CTC、Kaldi pdf-id、Lingvo CE，三类不同模型和目标对齐文件 | Whisper base/small/medium，同一固定目标文字 DecoderCE（含 EOS） | 共享代理比较控制代理构成；复用既有 CE token 对齐与前端，改变了模型族、目标损失和梯度分布，不能叫原完整系统复现。 |
| 论文公式 1/8 的不缩放 input dropout；源码仅 Kaldi 路径在外部 NumPy 做 dropout | 所有三个代理统一显式 mask，p=.5 | `kaldi/ori_yuxuangf.py:69,268` 默认 drop probability=.5。统一以论文公式 8 定义共享平滑，保留输入多样性；不是模型 train 模式 dropout。 |
| 原代码在 dropout 后的 placeholder 输入上求梯度，外部 NumPy mask 无可微链路 | 对 `delta` 穿过 mask 求导 | 论文公式 8 的导数对象为原 x；共享 PyTorch 图保持这一明确定义。此处不同于原外部 NumPy 的输入梯度近似。 |
| 论文公式 2/8 对称均匀噪声；Kaldi `add_noise` 默认 U(-4000,4000)，NOISE=True | 全代理、每次新采样 U(-4000/32768,+4000/32768) | `ori_yuxuangf.py:58,60,168,353`；以 PCM16 到归一化幅度坐标换算，保留噪声幅度比例。变换输入可暂出 [-1,1]，公式 8 本身无 clamp；最终保存候选严格投影。 |
| DS 内部独立 N(0,2)；Lingvo 的一次 U(0,1) 固定噪声在 `audio+noise` 和 pass-in 处重复加入 | 删除两类代理专用内部噪声，统一上一行 | `attack.py:117`；`Ensenmbleattack.py:323,347,354` 与 `generate_imperceptible_adv.py:182`。这两类是原模型路径细节，不再与共享平滑叠加，不把固定的 U(0,1) 误认成初始化扰动。 |
| 每模型五次梯度先求和，mean(abs) 归一化，逐代理 momentum=1 | 原样保留公式/计算次数 | `Ensenmbleattack.py:335–377` 与论文公式 8–10。float64 归一化及零分母规则是明确数值处理；不偷偷省计算或使用每次归一化。 |
| RGE 在全部平滑结束后随机选择 AS/DS/LG 一路方向 | 对 base/small/medium 均匀抽一路 | `Ensenmbleattack.py:388–390`，仅模型顺序映射改变。Python 专用 RNG 可恢复；不同于原进程全局 RNG，不承诺相同历史随机轨迹。 |
| DGWE 注释分支 `exp(-norm(grad_*2))` 后除总和，论文 sigma=1 | 在逐代理动量方向上 `softmax(-L2)` | `Ensenmbleattack.py:392–399` 与论文公式 11。避免所有 exp 变零导致 0/0；不改成按 loss 加权。源码一行波形矩阵的矩阵 2-norm 与展平向量 Euclidean norm 相同。 |
| DS/Lingvo 的 selected direction 取 sign，再传入 TF Adam(lr100) 执行下降；Kaldi 使用负 pdf loss、自写 +ceil Adam(lr100) | 单个共享标准 sign-Adam 下降，lr100/32768，betas .9/.999，eps1e-8 | `attack.py:44,147–150`，`generate_imperceptible_adv.py:48,205,215`，`ori_yuxuangf.py:626–675,749`。统一 CE 正损失后必须下降；去掉整数 ceil、定制时间计数及三路不同符号。eps 使用共享标准 Adam 定义，与 TF1 原生 Adam 的 epsilon 位置有微小数值差异。 |
| Kaldi 在每个平滑样本后还执行其内部 delta/m/v/t 更新；三路独立 optimizer、旧 delta 再累计并平均 | 删除 Kaldi 内步、异构独立 optimizer、外层累计平均，统一在相同当前候选求梯度后只更新一次共享扰动 | `Ensenmbleattack.py:360–361,422–430,440`。共享波形与共同约束避免保留三个相互不一致的代理私有输入；该删除是适配定义的一部分，不能描述成原源码逐操作等价或仅删云日志。 |
| 初始化 `audio_new=audio`、各模型 delta 清零；另外有用于 Lingvo 的固定 noise | `delta=0`，无目标录音混入或随机起点 | `Ensenmbleattack.py:283–324,330–334`；保留无扰动起点，无初始化搜索。target recording 可向各法开放，但本适配仅使用文字目标。 |
| DS/LG/Kaldi 不同 PCM 边界、可累计超出单一路扰动限幅 | 共同归一化 L∞≤.025 与波形 [-1,1] | 原 `attack.py:108`、LG initial_bound=2000、Kaldi ±5000 不能同时照搬且称公平约束；共同预算协议要求统一候选约束。 |
| loss 比例及阈值调整只用于显示 loss；云识别返回值只写日志；每10步代理 decode | 不执行显示启发式、代理 decode 或云调用 | `Ensenmbleattack.py:383–386,432–463`、`write_log`。RGE/DGWE 的 new_grad 不依赖显示权重；`write_log` 返回值被 `_` 丢弃，云结果未反馈更新或选择。只据此已核路径描述，不能把整篇包含 API 查询实验的论文称为全程零查询。 |
| 固定 4000 轮并按间隔输出 | runner 统一预算内最后完整保存候选 | 方法比较以共同时间为准，不用代理或受测输出选择最佳轮次。适配器本身无墙钟、早停或文件保存逻辑。 |

表中的删除项和共同约束已由 root 确认作为 v1 定义；未进行对新结果的调参。`EnsembleConfig` 暴露数值以便审计与 toy 检验，正式 v1 使用本文件固定默认值；改变平滑次数、幅度、动量、lr、Adam 或初始化需另登记版本，不能继续冒称本文冻结配置。

## Runner 接口与恢复

把 `public_benchmark` 加入模块路径后：

```python
from rge_adapter import RGEAdapter, DGWEAdapter, EnsembleConfig, AdapterStepError

adapter = RGEAdapter(source, config=EnsembleConfig(epsilon=.025),
                     seed=registered_seed, names=("base", "small", "medium"))
# DGWEAdapter 构造与调用相同。
# 使用已经离线设置 tokens/target 的共享 Objectives 实例，不导入旧实验来运行其主函数。
def loss_fn(name, waveform):
    return objectives.loss(name, "decoder_ce", waveform)

diagnostics = adapter.step(loss_fn)
candidate = adapter.waveform()
state = adapter.state_dict()
# runner 自己原子保存 state 与 candidate，保存时间属于共同生成预算。

restored = RGEAdapter(source, config=EnsembleConfig(epsilon=.025),
                      seed=registered_seed, names=("base", "small", "medium"))
restored.load_state_dict(state)
```

输入的 device 决定计算 device；导入和 CPU 构造不初始化 CUDA。正式调用需保持 grad enabled，代理模型 eval/frozen。适配器不修改环境变量，不读 Hugging Face、不下载模型、不设全局随机种子，不创建 CUDA generator。

状态仅包含 CPU tensor 和 Python builtins，支持 `torch.save` / `torch.load(weights_only=True, map_location="cpu")`。状态 schema=1，包括方法版本、完整 config、有序代理名、源波形、扰动、三路历史动量、Adam m/v、完成步数、尝试数、逐代理及总调用计数、失败状态、最近诊断，以及两个专用随机流：CPU torch augmentation generator 和 Python RGE selection Random。augmentation 每次先抽 mask 再抽 noise；循环顺序为 j 外、代理内；DGWE 不额外消耗 selection RNG。CPU 采样再传入设备保证同 RNG 状态的 mask/noise 可跨设备恢复；不承诺 CPU/GPU 或不同底层库的浮点运算逐位一致。

`load_state_dict` 核对 schema/method/version/config/代理顺序与源波形的精确 dtype/shape/内容，防止串对；还核对有限 optimizer 状态、非负 variance、扰动与波形范围以及计数一致性。恢复时目标 tokens、模型状态、输入/权重 SHA、累计预算与候选文件的核验由 runner 负责；适配器状态不是整个实验的证据封存。

`step()` 返回 JSON-safe 诊断：`step/steps/attempt`、三代理平均 `losses` 与其求和 `loss`、`loss_calls/grad_calls`、`per_proxy_calls` 和累计计数、归一化分母、零梯度代理、动量范数、weights、随机选择索引/代理、`finite/completed/updated`、实际更新幅度和候选范围。只有完成 15/15 计算且数值有效后才提交扰动、动量、Adam 与 steps。

若本轮失败，抛出 `AdapterStepError`，其 `.diagnostics` 保留本轮实际开始的调用数和错误类型；loss 调用开始前计一次，`autograd.grad` 开始前计一次，因此失败不会虚报为整轮 15/15。上一个完整候选和 optimizer/momentum 不变，已消耗的 RNG 与计数保留；adapter 标记 failed 并拒绝重试，不自动赠送数值重启。runner 应保存失败诊断和实际费用；基础设施恢复与预算规则由公共协议统一处理。

## CPU 验证与范围

运行：

```bash
$WORKSPACE/TriShardBench/.venv/bin/python -B -m unittest discover \
  -s $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/rge_adapter \
  -p test_adapter.py -v
```

十项测试涵盖中央差分检验 dropout 链式梯度、随机 unscaled dropout 的解析线性导数、以真实 closure/hook 独立核对每轮 15 loss/15 backward、固定 RNG 与 weights-only 序列化恢复、DGWE 在全部直接 exp 下溢时的解析权重比和动量依赖、目标下降符号、首步 Adam 幅度、L∞与波形投影、零梯度、失败部分计数及恢复身份校验。验证脚本最后确认 CUDA 未初始化。具体运行结果在 `cpu_validation.json`。

本目录未加载真实 Whisper 模型、未生成正式对抗音频、未开始 GPU smoke 或计入任何 GPU 费用。CPU 测试通过只表示这些数学与接口性质已成立。真实代理目标若在固定预算内未达，应记录该适配条件下的优化/迁移限制，不能把零成功当作原作者方法整体性能，也不能据失败结果事后改幅度或删样本。
