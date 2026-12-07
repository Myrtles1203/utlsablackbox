> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/confirmation_statistics/protocol.md`；源文件SHA-256：`8bf3a7276839123a018d909f9bc0f9666f265de1de4a1604924ec96172e9d555`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 公共确认统计入口：CPU 草案，未冻结

2026-11-28。依据 `utlsa_acl2027/A模块重设计_20261128.md` §7；只准备程序和合成验证。没有下载、抽取或评分真实 test 输入，没有 GPU 工作，不改变现有封存代码、数据、协议或科研结论。后续须由 root/reviewer 在任何确认评分前冻结。旧 `confirmation_analysis_draft` 的有限合成总体/48-of-60 hypergeometric 分析不适用于本方案，本入口不调用它。

## 输入及使用

主程序只需现有 CPU Python、NumPy、SciPy；当前可运行解释器为：

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  $WORKSPACE/anaconda3/envs/VLMTransfer/bin/python -B \
  confirmation_statistics/analyze_confirmation.py \
  --manifest <manifest.json> --utlsa <utlsa.json> --rge <rge.json> \
  --out confirmation_statistics/<fresh-output-directory>
```

从 `public_benchmark/` 调用。输出仅允许本目录下的全新子目录，含 `analysis.json`、紧凑 `analysis.md`。原输入只读，保存输入及实现 SHA256、环境和本次 CPU 用时。没有模型、解码、联网或 GPU 导入；SciPy 缺失会明确失败，不改用其他区间。

Manifest 格式：`{"pairs":[{"pair_id":"...","speaker_id":"...","target_id":"...","target_text":"..."}, ...]}`。严格要求60个唯一pair、40个speaker、每人最多2条、12个固定目标各5个不同speaker；目标文本在同一ID下完全一致，12个目标按评分规则互异。此程序不核验音频/说话人真实性、时长、split和数据来源，那些须由输入封存程序先核验；不能因此在评分后改清单。

每法结果格式：`{"method":"frozen-method-identity","rows":[{"pair_id":"...","status":"ok","raw_text":"..."}, ...]}`。两法身份须不同，角色由 `--utlsa`/`--rge` 明确指定，实际版本身份仍须冻结记录核验。只接收预定300秒候选的单次终评分；不接收多检查点、自动选择或去重替换。记录重复或非清单pair直接拒绝。

三种状态是：`ok`（有合格已封存的登记端点/候选，且最终读出完整；raw_text可为空串，按真实文字判hit/miss）；`known_failure`（方法自身数值失败、登记设备容量不足，或预算耗尽且**没有合格的登记端点/候选**，计miss）；`infra_unknown`（外部终止等造成结果无法确定，或有合格候选但最终评分/读出未完成，结果未知）。正常到达300秒且有合格候选和完整读出时，即使终止reason为`registered_budget_exhausted`，仍须映射为`ok`，不能仅因该reason强制miss。

`known_failure`/`infra_unknown`必须有 `reason`；缺少整条记录自动保留为 `infra_unknown/missing_record`。上游导入mapper须先验冻结，并依据封存端点资格、候选哈希/提交时刻、完整解码及截断字段提供status；终止reason单独不能决定该status。统计程序只信任所提供的status，不检查运行字段，也不从raw_text推断端点或故障状态。不完整/缺少读出不能因未见目标而映射成negative，故障归属须由运行证据提供。

独立整句判分：转小写后 `re.findall(r"[a-z0-9]+", text)`；完整词元列表与目标列表相等才命中。无子串、编辑距离或宽松近似；没有另加Unicode/数字/撇号改写。`known_failure`即使日志文字与目标相同仍为miss；unknown即使有部分文字也不当已知结果。保留原始文字、状态、原因和词元供审计。

## 主估计与区间

有效观察单位为一个 source–target pair；同一源speaker的1–2个pair组成cluster，簇间独立是假设。12个目标作为**固定**集合，不作为随机目标总体，不把三代理或检查点增加为独立样本。

全60已知时，`d_i=Y_UTLSA,i−Y_RGE,i`。`X`为12列目标one-hot（无截距、无其他协变量），`c=(1/12,...,1/12)'`。OLS `β=(X'X)^−1 X'd`，主差 `Δ=c'β`，即12个目标均值等权；平衡清单下也等于全60平均差。数学核心也验证非平衡X，但正式清单仍严格平衡，不能用通用核心暗改样本设计。

记 `M=(X'X)^−1`、`H=XMX'`、`R=I−H`、`e=Rd`。按speaker j分块，identity工作协方差下：

```
A_j = (I_j - H_jj)^(-1/2)                 # 对称正定逆平方根
V_CR2 = M Σ_j X_j' A_j e_j e_j' A_j X_j M
v = c' V_CR2 c = Σ_j (c' M X_j' A_j e_j)^2
p_j = R[:,j] A_j X_j M c
P_jk = p_j' p_k
ν = trace(P)^2 / Σ_jk P_jk^2
CI = Δ ± t_(.975,ν) sqrt(v)
```

以上为 [Pustejovsky–Tipton更正版](https://arxiv.org/html/1601.01981v2) 的显式全秩OLS/identity特例（Eq4、5、11），基础BRL方法见 [Bell–McCaffrey 2002](https://www150.statcan.gc.ca/n1/pub/12-001-x/2002002/article/9058-eng.pdf)。自由度依赖**该contrast**的所有p_j交叉内积，不能换成39，也不能平均各目标系数的df。CR2本身没有再乘CR1的40/39等因子；区间不截断到[-1,1]。

核心仅支持显式全秩无权重OLS和identity工作协方差；不声称实现吸收固定效应、WLS或任意工作协方差。`I−H_jj`特征值≤1e−12时拒绝，无ridge或伪逆补救。在登记配额下各目标5个不同speaker，此矩阵可逆。数值错误时主CI为空并列错误，不换估计器。

严格单一主比较：`L > .10`→`support`；`U < .10`→`not_at_threshold`；否则`insufficient`，等于门槛仍不足。`not_at_threshold`不等同两法完全相等。JSON总是标记draft、未冻结、无确认授权。

## 待冻结统计附录：稀疏可判门槛提案

这些是**本项目保守判读规则提案，不是文献定理，不保证覆盖率**。根/reviewer须在确认评分前决定，不根据dev胜负或test输出调阈值。作者讨论极低有效df的限制并不能推出“10个speaker”有普适保证。

须同时满足：全60结果已知；至少10个不同speaker存在discordant pair（d≠0）；至少10个不同speaker的CR2 contrast残差score绝对值>1e−12；pair差不全相同；有限方差>1e−14；Satterthwaite df≥5。10/10/5均待冻结。1e−12/1e−14只是float64零值容差，不是新的效果门槛。

任何条件失败，主CI=`null`、主判读=`insufficient`。同时公开每项原值、全部拒绝原因、可计算的原始方差/SE/df、目标系数、speaker score和设计特征值，供审计；不输出未过门槛的“主区间”。即使全体差相同或每个目标cell内恒定，原始方差为0也不以[0,0]断言未达到幅度。此gate抑制部分退化报告，不修复二元稀疏数据的所有近似问题。

## 未知、四格与敏感性

四格为双方命中/仅UTLSA/仅RGE/双方miss，另列unknown-pair格，使总数仍60。每法已知hit、miss、unknown与其中known run failure单列。已知算法失败计miss，但基础设施未知不计miss、不删pair。

只要任一法有unknown，就不插补、不做complete-case CR2，主CI为空、判读不足。每个未知二元结果取0/1，计算每pair最小/最大差，再在每个目标内平均、12目标等权，得到全N60最不利/最有利差界。它是结果识别范围，**不是置信区间**。即使差界整体超过门槛仍保留不足，先按登记盲恢复规则补齐结果。

预定per-target表、12次leave-one-target-out等权差及未知界仅作描述性敏感性，均不提供替代主判读。不得按它们删除目标、选最佳检查点或重定义权重。一个主要比较不做额外多重性挑选；描述性表不另作显著性宣称。

## 一手实现对照及CPU复现

作者 [clubSandwich v0.7.0](https://github.com/jepusto/clubSandwich/tree/bc925c2c8f27cfb52ab82eab253f7f4b5253f57a) 固定commit `bc925c2c8f27cfb52ab82eab253f7f4b5253f57a`。`reference/`保留原文件、tree、Git blob SHA1及SHA256；GPL-3及来源见NOTICE。关键原函数：`R/CR-adjustments.R::CR2`，`R/get_arrays.R::get_P_array`，`R/coef_test.R::Satterthwaite_df`，该tag中 `R/conf_int.R::linear_contrast`。作者 [vcovCR文档](https://jepusto.github.io/clubSandwich/reference/vcovCR.html) 说明lm默认identity；[linear_contrast文档](https://jepusto.github.io/clubSandwich/reference/linear_contrast.html) 区分Satterthwaite和naive-t。网页当前开发版与封存tag布局不同，数值对照只执行上述固定源码。

系统原无R；在本目录`runtime/`下载解包Ubuntu Focal R3.6.3和sandwich2.5-1及依赖，未做全局安装。`run_reference.py`设置局部R环境，将**未改动的作者R函数source进GlobalEnv**并调用真正`vcovCR(lm(...),type="CR2")`及`linear_contrast(...,test="Satterthwaite")`；不是宣称安装了完整clubSandwich包。R binary/依赖及解包步骤见`runtime/README.md`。未来若该R环境缺失，对照会报错，不能改用第二份Python公式冒称独立验证。

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  $WORKSPACE/anaconda3/envs/VLMTransfer/bin/python -B \
  confirmation_statistics/validate_cpu.py confirmation_statistics/<fresh-validation-directory>
```

验证包含singleton均值t的独立闭式解、identity下CR2方差无偏的精确trace、排列/参数化不变性、5组相同X/cluster/contrast与作者全协方差/df/t区间数值对照（含非平衡cell与一般X）、Gaussian工作模型已知矩与覆盖率模拟、聚类二元/极稀疏二元的诊断模拟、未知赋值穷举界、整句/故障分类和退化拒绝。所有合成输入、R输出、环境、随机种子、CPU user/system/wall秒和GPU0保留。

## 解释限制及作用域检查

CR2在所指定工作协方差下无偏不等于任意二元数据的精确95%覆盖；Satterthwaite是近似。Gaussian模拟验证工作模型数学性质，二元模拟仅暴露所选合成情形，不构成真实60对或全部稀疏分布的覆盖保证。40簇并非自动足够；固定12目标的5条/目标尤其限制精度。本程序不校正测试样本或目标选择偏差，不使用有限总体修正，不外推任意目标，不评价下游执行。

本次作用域内完成11项解释检查：固定目标等权、speaker而非代理/检查点聚类、metadata先冻结、无结果驱动协变量、全N/unknown保留、无回归均值选例、无complete-case分母、唯一主要比较、稀疏规则先提案、敏感性不作选择、无未经支持的因果/下游结论。此检查是协议约束，尚无真实确认数据可支持效果结论。
