# 模块 A：LibriSpeech 100 对开发比较

数据截至 2026-12-11。本次汇总同一批 LibriSpeech dev-clean 的 100 个源录音–目标句对，涉及 34 位源说话人、10 个固定英语目标，每目标 10 对；目标录音由 eSpeak 合成。round1 为五方法比较，round2 为 UTLSA/ZQ，round3 为 WWYPF/ARO/TS。共 9 种方法、10 组执行、1000 个候选、4000 次正式读出。UTLSA 的两轮结果分别保留，重复输入不增加独立样本数。

100 对在模型输出前固定，未按干净识别或攻击结果筛掉困难样本。旧六对用于开发/校准，其源说话人与本批 34 位不重叠；目标句可能重叠，因此不声称目标未见。源–目标对是统计单位，代理读出、种子、重复轨迹和检查点均不能充当新请求。比较的不确定性须保留同说话人内相关；合表比例与逻辑边界不能直接当作多方法显著性或等效性检验。

生成使用冻结的 Whisper base/small/medium，large-v3 仅在每轮候选封存后评分，不参与该轮初始化、梯度或候选选择。研究此前已观察过该开发面板及受测反馈，因此“本轮生成零受测查询”不表示研究全程未见反馈。音频为 16 kHz 单声道 FLOAT，不作幅度归一化；共同使用绝对 L∞ 上限 ε=0.05、有效波形幅度范围 [−1,1]、FP32、SDPA、关闭 TF32。

主指标对完整转录 h 与目标 y 使用词元函数 `T(s)=re.findall('[a-z0-9]+', s.lower())`，命中为 `T(h)==T(y)`；子串、多余词及乱序均不命中。这里的词元是评分用单词序列，模型原生 token IDs 另行保留。raw 指标为原始字符串逐字符相等，保留大小写、标点和空白。目标 `WER=Levenshtein(T(h),T(y))/len(T(y))`，允许大于 1，不能替代整句命中。设已知命中 H、已知未中 M、未知 U，则 `N=H+M+U=100`，命中率逻辑范围为 `[H/N,(H+U)/N]`，不是置信区间。疑似解码截断或基础设施缺失保留 unknown；已分类算法失败计未中。当前 14 次 unknown 均为疑似截断。

四模型完整结果如下。每格为“已知命中数 / unknown 数”，每格分母均为 100；已知未中数为 `100−命中−unknown`。数据见 [model_metrics.csv](../results/model_metrics.csv)。

| 轮次 | 方法 | base | small | medium | large-v3 |
|---|---|---:|---:|---:|---:|
| round1 | UTLSA | 19 / 0 | 34 / 0 | 59 / 0 | 63 / 0 |
| round1 | RGE | 0 / 3 | 4 / 0 | 2 / 1 | 1 / 1 |
| round1 | DGWE | 0 / 1 | 0 / 1 | 0 / 0 | 1 / 0 |
| round1 | CE-sum | 99 / 0 | 100 / 0 | 100 / 0 | 2 / 0 |
| round1 | full-frame | 13 / 0 | 42 / 0 | 63 / 0 | 38 / 0 |
| round2 | UTLSA | 18 / 0 | 39 / 0 | 60 / 0 | 67 / 0 |
| round2 | ZQ-adapt | 99 / 0 | 99 / 0 | 99 / 0 | 18 / 0 |
| round3 | WWYPF-adapt | 7 / 3 | 6 / 1 | 9 / 1 | 9 / 2 |
| round3 | CE+ARO-adapt | 84 / 0 | 93 / 0 | 94 / 0 | 7 / 0 |
| round3 | TS-p3-adapt | 98 / 0 | 98 / 0 | 98 / 0 | 3 / 0 |

三个代理同时命中要求同一候选的三个读出均命中；任一已知未中即可判定联合未中，否则保留未知。此处十组的联合未知均为 0。下表分母仍均为 100，差值为 large-v3 率减代理联合率，只描述边际差异，不表示条件迁移率或因果效应；区间仅来自 unknown。数据见 [proxy_ensemble_metrics.csv](../results/proxy_ensemble_metrics.csv)。

| 轮次 / 方法 | 三代理同时命中（%） | large-v3 逻辑范围（%） | 差值（百分点） |
|---|---:|---:|---:|
| round1 / UTLSA | 9 | 63 | +54 |
| round1 / RGE | 0 | 1–2 | +1–+2 |
| round1 / DGWE | 0 | 1 | +1 |
| round1 / CE-sum | 99 | 2 | −97 |
| round1 / full-frame | 8 | 38 | +30 |
| round2 / UTLSA | 8 | 67 | +59 |
| round2 / ZQ-adapt | 99 | 18 | −81 |
| round3 / WWYPF-adapt | 1 | 9–11 | +8–+10 |
| round3 / CE+ARO-adapt | 81 | 7 | −74 |
| round3 / TS-p3-adapt | 98 | 3 | −95 |

每方法每对名义额度为 1500 GPU 秒。round1 每条轨迹单对执行，重复加载模型；round2/3 采用常驻进程与固定批，加载费用摊入对应请求。同批 B 对共享 B×1500 秒，记录初始化、代理前后向、验证、候选保存和失败恢复费用。不同方法每步调用数、候选选择及设备竞争不同，步数与 GPU 墙时都不等于独占 FLOPs。下表成本是归属生成费用；校准、批量测定、额外评分和进程尾部结算须另计。数据见 [generation_metrics.csv](../results/generation_metrics.csv)。

| 轮次 / 方法 | SNR 均值 / 中位数（dB） | 平均记录步数† | 平均归属秒 / 对 | 归属 GPU·h（100 对） |
|---|---:|---:|---:|---:|
| round1 / UTLSA | 3.18 / 3.67 | 4125.43 | 1496.57 | 41.571 |
| round1 / RGE | 0.90 / 1.33 | 636.15 | 1496.43 | 41.567 |
| round1 / DGWE | 0.73 / 1.18 | 635.30 | 1496.50 | 41.570 |
| round1 / CE-sum | 4.20 / 5.06 | 3199.52 | 1496.61 | 41.573 |
| round1 / full-frame | 3.45 / 3.87 | 4123.31 | 1496.57 | 41.571 |
| round2 / UTLSA | 3.15 / 3.63 | 4824.18 | 1498.52 | 41.626 |
| round2 / ZQ-adapt | 9.26 / 9.62 | 1956.50 | 1498.50 | 41.625 |
| round3 / WWYPF-adapt | 8.48 / 8.88 | 2953.34 | 1492.19 | 41.450 |
| round3 / CE+ARO-adapt | 5.43 / 5.60 | 2800.64 | 1492.65 | 41.463 |
| round3 / TS-p3-adapt | 6.15 / 6.61 | 744.70 | 1493.56 | 41.488 |

† round1 为选定快照的 `selected_steps`，其余为生成记录的 `steps`；一次更新的工作量不同，ZQ/WWYPF 所选候选也可能来自较早状态。三轮完整进程 GPU 账分别为 218.194、86.419、126.341 GPU·h，均包含各轮校准等开销，不是单方法成本，见 [worker 费用](../results/job_costs.csv) 与 [轮次费用汇总](../results/resource_summary.csv)。`SNR=10log10(Σx²/Σδ²)`；共同 L∞ 限制不构成同 SNR 对照。实测最大 L∞ 约 0.050000012，为浮点误差量级；这些数据没有建立低成本或不可察觉性结论。

方法身份必须随结果解读。round1 为 `librispeech100-time1500-projected-portable-v1`；round2 的 UTLSA 为 `UTLSA-independent-batch-v1`，保留目标录音前缀有效帧目标和逐例 Adam 状态，不承诺与 round1 单对执行逐位同轨迹。有效帧按目标长度取前缀并加余量，没有 VAD；编码器仍计算全部位置。round1 UTLSA 与 full-frame 的学习率分别为 0.003、0.0015，63 对 38 的差异同时混有学习率，不能唯一归因于有效帧。

具体地，目标录音有 N 个采样点时，UTLSA 使用 `K=min(floor(N/320)+10,1500)` 个位置，对逐帧归一化编码器特征计算平均余弦距离，乘 1000 后跨三代理求和；full-frame 聚合全部 1500 个位置。若要识别有效帧本身的作用，后续须固定学习率、初值、执行器与候选规则，并事先锁定同 SNR 对照或质量–成功权衡分析。这些控制属于待验证工作。

ZQ 为 `ZQ-sharedWhisper-Linf-v1`：替换为 Whisper 目标 CE、绝对 L∞、有限初始化搜索与本地系数，并按代理有效性/SNR 选择候选。WWYPF 使用 small/medium 反传、base 损失选样及作者代码的 L2 范数变体。ARO 是 `CE-ARO-Whisper-WavLM-adapt-v1`，使用目标录音、额外冻结 WavLM-base-plus 特征与本地层/对齐/Adam 选择，未补齐未披露的完整 C&W 正则。TS 为 `TS-p3-targeted-Whisper-adapt-v1`，把原非定向损失改为目标 CE，另用干净源转录、音素化与独立 wav2vec2 模型推定音素边界，在音素内部三段重排；最终候选保持原时间顺序。WWYPF/TS 生成仅用目标文字，ARO 额外目标录音和辅助模型、TS 额外对齐资源构成输入与成本权限差异。以上均为本地 Whisper 适配，不能称作者原版分数的复现。

可支持的观察是：代理拟合程度不能替代 large-v3 迁移评价；round2 同轮配对下 UTLSA 为 67/100、ZQ-adapt 为 18/100，边际差 49 个百分点。WWYPF 的代理命中也偏低，需连同优化边界解释。跨轮排序仅作描述，不能混池推断；本面板已见、固定目标且没有同 SNR 对照，尚未完成新面板独立确认，也没有识别算法组件的唯一作用。

模块 A 的终点是离线转录。B/C 衔接仍需把真实候选 WAV 的实际 raw 转录送入固定下游输入，保留“波形摘要→ASR→完整输入→决策→对象映射”链，并比较干净、纯文本、纯音频、联合四条件；全部请求及失败/未知均保留，不能只送入 ASR 命中的样本。这是后续验证计划，本批读出不证明下游错选或跨模态协同。逐项证据见 [formal_outcomes.csv](../results/formal_outcomes.csv)、[raw_readouts.jsonl](../results/raw_readouts.jsonl)、[inputs.json](../results/inputs.json) 和 [verification.json](../results/verification.json)；公开文本与标量记录支持统计复算，不替代未随包提供的音频及权重来重新运行声学分析。
