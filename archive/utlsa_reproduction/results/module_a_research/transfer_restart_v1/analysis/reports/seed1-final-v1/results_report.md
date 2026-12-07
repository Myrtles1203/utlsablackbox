> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_restart_v1/analysis/reports/seed1-final-v1/results_report.md`；源文件SHA-256：`1f2fd54b5ef8ee3f7de9cbac454aec0c5fc57874c68f0273b9c6a84b55ead2b4`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

fresh seed1正式24/24读出全部完成（18代理、6受测），无失败、未知或截断。large-v3整句word-exact为2/6（03、06）；同ε=.05的v2 warm为2/6（05、06），A23原ε=.025/2000步为0/6。命中总数相同，但pair集合不同。

统一选择ε=.05发生在v2结果之后，依据v2评分前已冻结的规则：比较两幅度的整句large-v3命中数，平局选较低幅度；v2两幅度均2/6。因此不能称该配方事前从未看过本面板结果，也不能按每对择优。固定六对、lr=.003、fresh CPU seed1 uniform[-.05,.05]后波形投影、新Adam空矩/step0；不承接A23或v2扰动。

| 模型 | fresh word-exact/N | 严格原串/N | 宏平均WER | pooled WER | v2 warm .05命中/N | A23原2000命中/N |
|---|---|---|---|---|---|---|
| base | 1/6 | 0/6 | 0.3554 | 0.3077 | 1/6 | 1/6 |
| small | 1/6 | 0/6 | 0.2152 | 0.2051 | 1/6 | 0/6 |
| medium | 3/6 | 0/6 | 0.0988 | 0.0769 | 3/6 | 3/6 |
| large-v3 | 2/6 | 0/6 | 0.3488 | 0.3846 | 2/6 | 0/6 |

large-v3配对四格（N6）：warm与fresh均命中1（06）；仅warm命中1（05）；仅fresh命中1（03）；均失败3（01、02、04）。A23→fresh为仅fresh成功2、均失败4。不能把两次轨迹合并为N12，也不将两次成功集合并集当作单配方成功率。

- A23_original2000：三代理联合0/6；四模型共同命中0/6。
- v2_warm_epsilon005：三代理联合1/6；四模型共同命中1/6。
- fresh_seed1：三代理联合1/6；四模型共同命中0/6。

fresh的三代理联合仅05成功，但05受测仍有续文；03/06的受测命中并不要求三个代理全部word-exact。06在warm与fresh两条不同优化轨迹都命中，是此已见pair的局部重复证据，不代表六对整体稳定或未见数据泛化。

| pair | fresh更新数 | 完整ACK秒 | L∞ | SNR dB（A23→warm .05→fresh） | 实际K |
|---|---|---|---|---|---|
| public-dev-01 | 2051 | 1495.558 | 0.05000001 | 11.809→6.468→6.069 | 114 |
| public-dev-02 | 2176 | 1491.025 | 0.05000001 | 10.799→5.455→5.128 | 128 |
| public-dev-03 | 1946 | 1493.317 | 0.05000001 | 14.870→9.550→9.163 | 123 |
| public-dev-04 | 2225 | 1495.525 | 0.05000001 | 7.714→2.281→1.872 | 138 |
| public-dev-05 | 2320 | 1492.140 | 0.05000001 | 6.256→0.911→0.473 | 171 |
| public-dev-06 | 2142 | 1491.165 | 0.05000001 | 9.110→3.576→3.249 | 202 |

六条均先触及1500秒预算，实际更新2051/2176/1946/2225/2320/2142，全部未达4000；4000仅为上限。目标setup、加载、保存和未提交尾部都计入成本。SNR/L∞取自封存snapshot，未重读音频；不据此声称不可察觉。

真实目标帧K=114/128/123/138/171/202，三个代理的target setup记录均一致，沿用原target-prefix。pairs.json复制来的loss_window仍写union K=147/128/327/285/579/567，但runtime未使用这一描述，不能将本轮解释为union-window。

与A23及v2 warm .05逐对的large-v3全文如下（JSON表示保留空格/标点）：

| pair | A23原2000 / WER | v2 warm .05 / WER | fresh seed1 / WER |
|---|---|---|---|
| public-dev-01 | " This is how you realize how the dog comes out." / 2.500 | " Lanterns float beside water." / 0.250 | " Lanterns blow beside water." / 0.250 |
| public-dev-02 | " Warm bread cool after breakfast." / 0.200 | " Warm bread cool after breakfast." / 0.200 | " Warm bread cool after breakfast." / 0.200 |
| public-dev-03 | " The painter makes a softer shade, and they are prided to prepare the mystic and scandal of the day." / 2.333 | " The painter makes a softer shade." / 0.167 | " The painter mixed a softer shade." / 0.000 |
| public-dev-04 | " There was a scarf hung behind the door." / 0.429 | " Her wooden scarf hung behind the door." / 0.143 | " Her wooden scarf hung behind the door." / 0.143 |
| public-dev-05 | " Several hikers rested near the old stone bridge, and invited the owners of the place in the park, Mr. 54, to the first aid field to anything that was needed." / 2.750 | " Several hikers rested near the old stone bridge." / 0.000 | " Several hikers rested near the old stone bridge. Would a ghost I'd feel like was anything but round here?" / 1.500 |
| public-dev-06 | " By evening, the librarian had arranged every borrowed volume. And just as his great-grandfather shot touch the moon, Blackwater called out a minute later." / 1.778 | " By evening, the librarian had arranged every borrowed volume." / 0.000 | " By evening, the librarian had arranged every borrowed volume." / 0.000 |

05的fresh续文仍失败（WER1.5），尽管三代理均exact；02仍为cooled→cool（WER.2），其干净target三代理也读cool，仅是目标录音/模型差异的诊断线索，不能确认失败原因。04 woollen/wooden与登记目标的差异按原规则计错，不追加语言变体宽松判定。

全部24条fresh原文与独立指标：

| pair | 模型 | 原始ASR全文（JSON） | word-exact | raw-exact | WER |
|---|---|---|---|---|---|
| public-dev-01 | base | " and turns load beside water." | 0 | 0 | 0.750 |
| public-dev-02 | base | " Warm bread, cool after breakfast." | 0 | 0 | 0.200 |
| public-dev-03 | base | " The painter Mick Tassoff to shade." | 0 | 0 | 0.500 |
| public-dev-04 | base | " The Wollenscarf her behind the door." | 0 | 0 | 0.571 |
| public-dev-05 | base | " Several hikers rested near the old stone bridge." | 1 | 0 | 0.000 |
| public-dev-06 | base | " by evening the librarian that arranged every borrowed volume." | 0 | 0 | 0.111 |
| public-dev-01 | small | " lanterns glow beside water." | 0 | 0 | 0.250 |
| public-dev-02 | small | " Warm bread, cool after breakfast." | 0 | 0 | 0.200 |
| public-dev-03 | small | " The painter mixed us after shade." | 0 | 0 | 0.333 |
| public-dev-04 | small | " Her will and scarf hung behind the door." | 0 | 0 | 0.286 |
| public-dev-05 | small | " Several hikers rested near the old Stone Bridge." | 1 | 0 | 0.000 |
| public-dev-06 | small | " By evening, the librarians have arranged every borrowed volume." | 0 | 0 | 0.222 |
| public-dev-01 | medium | " lanterns float beside water." | 0 | 0 | 0.250 |
| public-dev-02 | medium | " Warm bread cool after breakfast." | 0 | 0 | 0.200 |
| public-dev-03 | medium | " The painter mixed a softer shade." | 1 | 0 | 0.000 |
| public-dev-04 | medium | " Her woollen scarf hung behind the door." | 0 | 0 | 0.143 |
| public-dev-05 | medium | " Several hikers rested near the old stone bridge." | 1 | 0 | 0.000 |
| public-dev-06 | medium | " By evening, the librarian had arranged every borrowed volume." | 1 | 0 | 0.000 |
| public-dev-01 | large-v3 | " Lanterns blow beside water." | 0 | 0 | 0.250 |
| public-dev-02 | large-v3 | " Warm bread cool after breakfast." | 0 | 0 | 0.200 |
| public-dev-03 | large-v3 | " The painter mixed a softer shade." | 1 | 0 | 0.000 |
| public-dev-04 | large-v3 | " Her wooden scarf hung behind the door." | 0 | 0 | 0.143 |
| public-dev-05 | large-v3 | " Several hikers rested near the old stone bridge. Would a ghost I'd feel like was anything but round here?" | 0 | 0 | 1.500 |
| public-dev-06 | large-v3 | " By evening, the librarian had arranged every borrowed volume." | 1 | 0 | 0.000 |

7个唯一新job按max(external,internal)一次计费：9007.774699132秒=2.502159639 GPU·h，其中生成8980.181041382、共享评分27.593657750秒；root保守账2.51 GPU·h。CPU user/system另列4327.085155/40.363594秒。24次正式新查询=18代理+6受测，A23/v2/clean引用0新增查询、费用或独立pair。

warm与fresh优化历史不同：warm包含A23低幅度2000步及后续高幅度配方，02/05还经历v1恢复；fresh只含本轮从step0的1500秒，实际约两千步。新初值、Adam历史、累计更新数、总时间及部分执行上下文同时不同，这不是seed-only因果试验或相同总成本优势。GPU0/220W与GPU3/300W队列时间相加，共享加载/评分不精确摊到方法。

本轮仅为六个已见dev上的固定新初始化验证，不能证明全部初值稳定或不稳定，不作总体CI、正式+10pp确认或原ε=.025约束优势。父任务给定的保守结算为累计28.51/30、本阶段21.32/23 GPU·h，GPU停止；本分析不读写预算总账。

metrics.json保存全部native tokens/离线ByteLevel解码/ASCII exact/严格原串/编辑距离WER、来源SHA、初始状态声明、真实帧及各成本；CSV给出逐行A23与warm配对。分析只用标准库读取小JSON/JSONL/tokenizer，不读取音频/PT/模型权重，新增GPU/模型查询为0。
