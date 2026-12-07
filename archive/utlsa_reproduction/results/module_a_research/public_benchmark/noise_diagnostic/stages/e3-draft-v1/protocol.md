> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise_diagnostic/stages/e3-draft-v1/protocol.md`；源文件SHA-256：`75f9dac7d0711f2b7f08f2ac4ac939f00616218210bd9baffba2273eeb499f0b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# E3 uniform-noise 单因素优化诊断：CPU 草案，未冻结/未放行

仅旧公共dev03、dev05；没有test访问。目标是分开记录clean CE与增强bank CE的连续变化，检验强均匀噪声是否与候选优化目标错配相容。不是确认、同时间效果比较或基线竞争力认证。已看A18输出后选择该两对，是探索性；两对仍是两个输入单元，三代理不是6独立样本。E2尚未评分；本CPU准备不由E2结果自动触发GPU。

## 固定两对×两条件

顺序固定：03-original_a、03-noise_zero、05-noise_zero、05-original_a；每条严格20完整更新。original_a调用冻结`rge_adapter.RGEAdapter`，`EnsembleConfig(noise_amplitude=4000/32768)`；noise_zero只改该幅度为0，wrapper独立ID=`RGE-sharedWhisper-noise0-diagnostic-v1`，不覆盖原v1。适配器内部state方法字符串仍是原类身份；wrapper另记录variant ID和完整config，恢复校验二者。

原source/target文本token、base/small/medium、FP32、SDPA、seed0、delta零初始化、dropout p=.5、每代理5次求导、meanabs归一化、momentum1、sign-Adam lr100/32768、L∞=.025及波形[-1,1]约束不变。直接调用原共享CE接口`Objectives.loss(...,"decoder_ce",waveform)`，不复制优化器或损失前端；不启用模型train模式。单位CE从原乘1000目标除回1000，训练增强loss与评估CE分列。

正式A18环境Torch2.6.0+cu124下已验证：相同形状的`uniform_(0,0)`仍消费与`uniform_(-a,+a)`相同CPU RNG；保留原adapter采样顺序，不省噪声抽样。两条件mask及RGE代理选择序列必须逐步相同；CPU验证同时检查20步adapter RNG/selection状态与两种输入噪声幅度。环境或该行为变化时失败，不暗改采样。原adapter独立RNG与评估bank RNG互不影响。

## before/after读数与封存

每pair用独立CPU Torch generator seed=`20261128+pair编号(3或5)`，预存15条mask及unit-amplitude U(-1,1)噪声到bank.pt，保存SHA。这里unit noise表示单位幅度，不是单位标准差。评估bank始终使用原a、p=.5；同pair跨两条件及before/after完全复用，不根据结果重采样。两条件优化仍使用原adapter自己的seed0流，bank不消耗它。

每轨迹在0更新和20更新各测clean3次F及bank15次F；共4×2×18=144额外F、0B，不缓存before，不混作训练随机增强loss。独立评估no_grad，无best/early stop。全部优化共80更新=1200F/1200 waveform backward启动；原账本只有backward-started计数，完整finite更新另确认梯度已返回。实际失败/恢复和重复评估调用据实记账，可能大于该无失败计划，不能赠送新额度。

每完整更新与0/20均用原A18原子snapshot保存candidate FLOAT WAV及完整adapter/RNG/Adam/momentum状态，恢复只从最新完整提交继续；每步保存约84次开销全在共同限额内。原WAV逐样本回读相等。只认已存完整20步端点，不将19步或更早best冒作20。所有4格候选/终态统一封存后，才直接调用原A18 `score_worker`执行12个proxy-only槽位；语言/task/greedy/max128/无timestamp等decode配置完整复用，不加载或查询large-v3。完整读出保留，恢复只补缺失读出；截断读出在诊断解释中为unknown，原raw score行保留。

主读数按pair逐代理报告`CE_after20−CE_before0`及`change(a=0)−change(original_a)`，另报三代理均值；负值表示下降更大。clean和固定bank两列各自计算，训练loss不替代它们。无CI、确认gate、最佳checkpoint或事后“明显改善”阈值。任一条件缺完整20步或before/after评估，该pair条件对比为空，全部4格仍保留。L∞、SNR、边界比例、调用量与12条文字只作辅助。

## 总费用、故障与恢复

拟同一GPU3、单任务**累计720秒**硬上限，包含进程导入、原身份核验/加载、全部生成/评估/每步保存、模型重载、解码、失败和退出。原模型文件身份用A18已封存全SHA加不变stat核验，不能重复大权重hash。复用A18 artifact/Clock/save_snapshot/model身份/评分/费用函数；本目录guard是原watchdog副本，只有本地import/worker路径解析及“登记硬上限”状态名称差异，来源SHA单列。guard杀本worker进程组，不操作其他GPU进程。

任何后续GPU执行需要root另给release，绑定input seal及独立review，owner=root、approved=true、allowed_modes.e3.device=cuda:3、总上限≤720。本目录不创建release/reservation，不自动启动或加时。独立guard记录完整external wall及CPU user/system；每唯一job收max(internal,external)，嵌套phase不相加。恢复先确认旧guard已关闭，只能用`total−sum(uniquejob maxcost)`剩余；0剩余拒绝重启，既往加载、丢失/未提交工作仍收费并另记审计。所有恢复仍同配置、初值/最新完整状态，不允许数值失败重试或重新选seed。

方法自身非有限loss/gradient为known_failure；OOM仅有独立证据确认自身需求超过登记设备容量时才known_failure，否则保留`OOM_capacity_cause_not_verified`为unknown，本入口不自行断言。共同内部预算到时、已启动但无完整20端点为`known_budget_truncation`，不是数值失败；尚未启动为unknown/not_started_budget。独立guard登记上限终止与其他外部抢占/OS终止分别记录；后者保留unknown、可在剩余额度盲恢复。只要完整20候选已保存，随后评估/读出缺失仅为相应readout unknown，不改变生成资格。无完整20条件不得进入完整20效果差。

## 入口（现阶段仅CPU）

使用A18同一Python环境，全部输出限定本目录新stage，原A18/E2/统计/诊断文件只读：

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
 $WORKSPACE/TriShardBench/.venv/bin/python -B \
 noise_diagnostic/runner.py prepare --stage noise_diagnostic/stages/e3-draft-v1
# verify / recover是CPU命令；run必须提供root --release，本次不执行。
```

prepare封存的是可审查**草案输入证据**（draft=true、frozen_by_root=false），不表示方法或GPU计划已冻结。复查完成后由根决定最终stage/release，不可因已有input_seal文件自动推定授权。CPU验证保留命令、失败原件、相同RNG、toy20更新调用计划、评估口径、故障/unknown、保存不覆盖、剩余预算与先封存后12proxy槽位证据。真实模型优化、GPU时间是否足够和任务结果尚未验证。
