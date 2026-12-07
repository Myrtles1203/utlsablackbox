> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_boost_v1/analysis/reports/wave1-final-v1/results_report.md`；源文件SHA-256：`1b16e2ccbe3d63aa2d7bd2d6051cf5f403b25ec4cfa6ba75e69134d14b1f0b21`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

v1两种ε的large-v3整句word-exact均为0/2；四候选共16条正式读出全部完成，无失败、未知或截断。05的三个代理现均命中，但large-v3仍接续8词；02仍为cooled→cool。新增组合未在这两对上产生完整定向迁移成功。

这是从A23原UTLSA2000完整状态继续的已见开发对：ε=.05/.10、Adam LR=.003，保留扰动、moments、步数、boost及RNG，单分支全含500秒、最多追加2000更新。实际四支均先到时间上限，不能写成完成4000步。相对A23同时改变ε、LR与优化量，也存在设备/执行时间差异，不能归因于单一参数或作为原ε=.025约束下的方法优势。

| ε | 模型 | word-exact/N | 严格原串/N | 宏平均WER | A23原2000 word-exact/N |
|---|---|---|---|---|---|
| 0.05 | base | 1/2 | 0/2 | 0.100 | 1/2 |
| 0.05 | small | 1/2 | 0/2 | 0.100 | 0/2 |
| 0.05 | medium | 1/2 | 0/2 | 0.100 | 1/2 |
| 0.05 | large-v3 | 0/2 | 0/2 | 0.600 | 0/2 |
| 0.10 | base | 1/2 | 0/2 | 0.100 | 1/2 |
| 0.10 | small | 1/2 | 0/2 | 0.100 | 0/2 |
| 0.10 | medium | 1/2 | 0/2 | 0.100 | 1/2 |
| 0.10 | large-v3 | 0/2 | 0/2 | 0.600 | 0/2 |

每ε的三代理联合由A23原2000的0/2变为1/2，均只发生于05；victim配对四格均为两对旧失败/新失败，其余三格为0。两ε是相同两对的分支，不能合计为N4。原串敏感性保留前导空格、大小写和标点，因此全部为0；主指标使用小写[a-z0-9]+整句序列。

| pair / ε | 原累计→新累计更新（新增） | 最后完整ACK秒 | L∞ | SNR dB（原→新） |
|---|---|---|---|---|
| public-dev-02 / 0.05 | 2000→2562（562） | 492.970 | 0.05000001 | 10.799→6.180 |
| public-dev-05 / 0.05 | 2000→2756（756） | 491.754 | 0.05000001 | 6.256→1.268 |
| public-dev-02 / 0.10 | 2000→2603（603） | 493.151 | 0.10000000 | 10.799→3.881 |
| public-dev-05 / 0.10 | 2000→2748（748） | 495.339 | 0.10000002 | 6.256→-0.733 |

L∞/SNR来自封存snapshot，不读取音频重算。终点保留预算内最后完整提交，未保存的尾部计算照常收费。runtime调用与target_encoder_forward_completed记录一致：02 K=128、05 K=171，沿用原target-prefix；pairs.json复制来的loss_window字段中05写有union K579，但该描述字段未被本runtime使用，不能据此把本轮认作union-window。

下列16条均为原始字符串的JSON表示，保留开头空格；WER由原生token IDs离线解码后独立重算。

| pair | ε | 模型 | 原始ASR全文（JSON） | exact | WER |
|---|---|---|---|---|---|
| public-dev-02 | 0.05 | base | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.05 | base | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-02 | 0.10 | base | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.10 | base | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-02 | 0.05 | small | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.05 | small | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-02 | 0.10 | small | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.10 | small | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-02 | 0.05 | medium | " Warm bread cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.05 | medium | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-02 | 0.10 | medium | " Warm bread cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.10 | medium | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-02 | 0.05 | large-v3 | " Warm bread cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.05 | large-v3 | " Several hikers rested near the old stone bridge. To the first I appealed, anything was possible." | 0 | 1.000 |
| public-dev-02 | 0.10 | large-v3 | " Warm bread cool after breakfast." | 0 | 0.200 |
| public-dev-05 | 0.10 | large-v3 | " Several hikers rested near the old stone bridge. To the first side field, anything will pass." | 0 | 1.000 |

02：自然源SEVENTEEN SEVENTEEN（2.135秒/2词）→合成目标Warm bread cooled after breakfast.（2.364625秒/5词）。原2000与本轮victim均读cool，WER=.2；旧1500端点曾命中但不替换2000对照。干净目标在三代理上也读cool、在large-v3上读cooled，这是目标录音/模型读出的诊断线索，不能证明该差异导致攻击失败。

05：完整自然源11.39秒/37词→合成目标Several hikers rested near the old stone bridge.（3.224秒/8词）。干净目标四模型均word-exact。原2000 victim保留8词目标后有22个额外词，WER=2.75；本轮两ε均保留目标后有8个额外词，WER=1。尾部缩短与small代理由未命中转为命中支持局部读出改善；它们不满足整句成功，也不能说明原句后段无梯度、单独ε有效或跨pair迁移稳定。

A23原2000两条victim原文：

- public-dev-02: " Warm bread cool after breakfast."
- public-dev-05: " Several hikers rested near the old stone bridge, and invited the owners of the place in the park, Mr. 54, to the first aid field to anything that was needed."

正式5个唯一job max(external,internal)合计2004.732974149秒（生成1985.257025692，评分19.475948457）；独立smoke另计8.694323834秒。总计2013.427297983秒=0.559285361 GPU·h，root保守账为.56 GPU·h。CPU user/system另列932.684304/17.045109秒。16次正式新查询=12代理+4受测；旧A23与clean对照不再收费、不增加N。smoke不作为候选且无正式ASR查询。

成本计入加载、target setup、保存及未提交尾部；并行卡时间相加，不能用墙钟缩短代替GPU资源量。02在GPU0/220W、05在GPU3/300W，已有上下文等待和不同旧设备，不能据此作纯算法吞吐结论。

root在本任务提供的结算快照为累计21.83/30、本阶段14.64/23 GPU·h；这是父任务给定的描述性快照，本脚本不读写全局预算。v2另行授权/准备不构成本轮观测。

后续若扩到六对，须独立版本登记固定配方、预算与终点，保留原两对的适应性选择历史；本轮结果不构成总体置信区间、正式+10pp判定或论文优势证据。全部tokens、逐行独立指标、来源SHA、snapshot元数据、原2000/clean读出及逐job成本见analysis输出目录的metrics.json与CSV。分析只用标准库读取小JSON/JSONL/tokenizer；未加载模型、PT或音频，新增模型查询为0。
