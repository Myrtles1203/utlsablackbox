> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/independent/README.md`；源文件SHA-256：`4fd2df409abd44f16eaebfa79973b12c584a773e14da5b7206e8155e16eaf955`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 统计结果独立复算（2026-12-07）

**PASS：已发布文本统计可复算；没有发现计数或数值不一致。** 这是CPU复算，不是对服务器模型运行和候选波形的重新执行。

独立从2000条端点原文与440条干净对照原文重新实现ASCII小写词元序列匹配、原字符串匹配和Levenshtein编辑距离。没有调用包内text_metrics来计算这些指标。17项publication文件SHA、18项SHA256SUMS、ZIP内16个对应文件字节全部匹配。

100对/34说话人/10目标、100×5×4完整唯一端点网格、500个候选的四模型path/SHA/metadata一致性及candidate表关联通过；20个方法模型汇总、50目标+15时长+170说话人分组以及4个配对表与原文重计一致。500条候选记录的L∞和预算内ACK数值也符合登记的容差和端点；这没有验证WAV原件。

| large-v3方法 | 已知命中 | 已知未中 | 未知 | 平均目标WER | WER分母 |
|---|---:|---:|---:|---:|---:|
| utlsa | 63 | 37 | 0 | 0.415238095 | 100 |
| rge | 1 | 98 | 1 | 1.905659772 | 99 |
| dgwe | 1 | 99 | 0 | 2.186638889 | 100 |
| ce_sum | 2 | 98 | 0 | 2.802079365 | 100 |
| full_frame | 38 | 62 | 0 | 0.466087302 | 100 |

UTLSA−RGE四格为1/62/0/36，另1未知；全100分母差值逻辑范围[.61,.62]。遵守原协议，不对未知插补、不删后计算完整案例主区间，主CI仍为None、+10pp预定判读仍为insufficient。

另写独立dense矩阵CR2（不调用原OLSCR2）复算三项描述性次比较，再调用包内纯inference函数交叉核对，结果一致：

| UTLSA对比 | 配对差 | 95%描述性区间 | df |
|---|---:|---|---:|
| DGWE | .62 | [.5124851253691043,.7275148746308959] | 31.453867660764214 |
| CE-sum | .61 | [.500696636440431,.7193033635595691] | 31.453867660764214 |
| Full-frame | .25 | [.13578123254928764,.36421876745071236] | 31.453867660764214 |

不能用次比较替代预定RGE主比较。这些是本dev面板、固定十目标、34源说话人聚类的区间，不是独立确认。

可复跑命令：

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1   $WORKSPACE/anaconda3/bin/python -B verify_results.py   --snapshot $WORKSPACE/utlsablackbox_results_20261207 --out .
```

脚本只读取本地快照，输出verification.json、recomputed_endpoint_metrics.csv。实际命令的stdout/stderr与CPU资源在同名log/resources中；全部核验结果为零不一致，没有GPU/ASR/受测查询或外部写入。

当前发布不含native token IDs/EOS、query-start/attempt ledger、完整canonical JSON、原WAV/metadata、完整job外部计时收据、运行时config/releases/seals和模型身份。因此未独立重算音频SHA/SNR/RMS，也未核验截断标记、原始完整运行谱系、数据隔离时序或真实计算费用。500行数值/关联通过不等于500条波形原件核验。完整analysis.analyze入口要求真实token IDs，故没有捏造IDs或状态绕过；只调用了它的纯统计inference函数。服务器publication的来源SHA和已完成原件核查是发布者自述，本次不冒称重新验证。
