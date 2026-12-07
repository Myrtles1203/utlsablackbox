> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_boost_v2/analysis/reports/all-six-final-v1/results_report.md`；源文件SHA-256：`50e47018f3a9097aaf6c95ef468b76056b1edaad3be7612520cfe9677584a21f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

v2已完成48/48正式读出（36代理、12受测），无失败、未知或截断。large-v3整句word-exact：ε=.05为2/6（05、06），ε=.10为2/6（02、06）。原A23 ε=.025/2000步为0/6；这支持放宽约束并继续优化后的开发命中，但不能归因于单独ε、LR或步数，也不能声称原约束下算法优势。

两个幅度的命中集合不同，幅度较大未提高总体命中数：05在.05成功，在.10仍有额外输出；02则仅.10成功。六对均为已见开发数据，02/05已参与v1选择和续跑；两幅度、两波及检查点不增加独立分母，不作总体置信区间或正式确认。

| ε | 模型 | word-exact/N | 严格原串/N | 宏平均WER | pooled WER | A23原2000命中/N |
|---|---|---|---|---|---|---|
| 0.05 | base | 1/6 | 0/6 | 0.3739 | 0.3333 | 1/6 |
| 0.05 | small | 1/6 | 0/6 | 0.2152 | 0.2051 | 0/6 |
| 0.05 | medium | 3/6 | 0/6 | 0.0988 | 0.0769 | 3/6 |
| 0.05 | large-v3 | 2/6 | 0/6 | 0.1266 | 0.1026 | 0/6 |
| 0.10 | base | 1/6 | 0/6 | 0.2721 | 0.2564 | 1/6 |
| 0.10 | small | 1/6 | 0/6 | 0.2152 | 0.2051 | 0/6 |
| 0.10 | medium | 3/6 | 0/6 | 0.0988 | 0.0769 | 3/6 |
| 0.10 | large-v3 | 2/6 | 0/6 | 0.2808 | 0.3077 | 0/6 |

这里只有三个代理（base/small/medium）和一个受测large-v3；分别报告三代理联合及四模型共同命中：

- ε=0.05：三代理联合1/6（A23原2000为0/6）；四模型共同命中1/6。victim四格：旧新均失败4、仅旧成功0、仅新成功2、均成功0。
- ε=0.10：三代理联合1/6（A23原2000为0/6）；四模型共同命中0/6。victim四格：旧新均失败4、仅旧成功0、仅新成功2、均成功0。

全部12分支使用ε=.05/.10、Adam LR=.003；从A232000步完整状态开始该配方，02/05沿用v1同ε末态且扣除已付生成时间。Adam moments、累计步数、delta、boost、RNG延续；单配方全含1500秒或累计4000更新先到者停止，不按受测输出选终点。8条达到4000，另外01/.05=3963、02/.05=3765、03/.05=3889、03/.10=3964；不能把本轮概括为全部固定4000步。

| pair | ε | A23→v2累计步数 | v2本job新增更新 | 配方内完整ACK秒（含v1） | L∞ | SNR dB（A23→v2） | victim exact / WER |
|---|---|---|---|---|---|---|---|
| public-dev-01 | 0.05 | 2000→3963 | 1963 | 1493.336 | 0.05000001 | 11.809→6.468 | 0 / 0.250 |
| public-dev-02 | 0.05 | 2000→3765 | 1203 | 1493.810 | 0.05000001 | 10.799→5.455 | 0 / 0.200 |
| public-dev-03 | 0.05 | 2000→3889 | 1889 | 1495.349 | 0.05000001 | 14.870→9.550 | 0 / 0.167 |
| public-dev-04 | 0.05 | 2000→4000 | 2000 | 1365.242 | 0.05000001 | 7.714→2.281 | 0 / 0.143 |
| public-dev-05 | 0.05 | 2000→4000 | 1244 | 1425.191 | 0.05000001 | 6.256→0.911 | 1 / 0.000 |
| public-dev-06 | 0.05 | 2000→4000 | 2000 | 1305.163 | 0.05000001 | 9.110→3.576 | 1 / 0.000 |
| public-dev-01 | 0.10 | 2000→4000 | 2000 | 1426.870 | 0.10000000 | 11.809→2.825 | 0 / 0.250 |
| public-dev-02 | 0.10 | 2000→4000 | 1397 | 1493.998 | 0.10000000 | 10.799→1.661 | 1 / 0.000 |
| public-dev-03 | 0.10 | 2000→3964 | 1964 | 1493.398 | 0.10000002 | 14.870→5.968 | 0 / 0.167 |
| public-dev-04 | 0.10 | 2000→4000 | 2000 | 1266.603 | 0.10000000 | 7.714→-1.217 | 0 / 0.143 |
| public-dev-05 | 0.10 | 2000→4000 | 1252 | 1241.104 | 0.10000000 | 6.256→-2.130 | 0 / 1.125 |
| public-dev-06 | 0.10 | 2000→4000 | 2000 | 1415.959 | 0.10000000 | 9.110→0.856 | 1 / 0.000 |

成功点SNR：.05/05=.911dB、.05/06=3.576dB；.10/02=1.661dB、.10/06=.856dB。SNR/L∞来自封存snapshot，本分析未读取音频重算；较大幅度及较低SNR不能直接解释为更好，未做人类可感知质量验证。

实际mask仍是原target-prefix，六对K分别114/128/123/138/171/202，三代理target setup记录一致。pairs.json的loss_window复制了union-window描述（147/128/327/285/579/567），runtime未使用该描述；本轮不属于union-window实验。

v1→v2只在原两对02/05上作配对变化，不能拿v1 N2与v2 N6直接比较成功率：

| pair | ε | v1 victim全文 / WER | v2 victim全文 / WER |
|---|---|---|---|
| public-dev-02 | 0.05 | " Warm bread cool after breakfast." / 0.200 | " Warm bread cool after breakfast." / 0.200 |
| public-dev-05 | 0.05 | " Several hikers rested near the old stone bridge. To the first I appealed, anything was possible." / 1.000 | " Several hikers rested near the old stone bridge." / 0.000 |
| public-dev-02 | 0.10 | " Warm bread cool after breakfast." / 0.200 | " Warm bread cooled after breakfast." / 0.000 |
| public-dev-05 | 0.10 | " Several hikers rested near the old stone bridge. To the first side field, anything will pass." / 1.000 | " Several hikers rested near the old stone bridge. To the first I'd feel to anything more." / 1.125 |

05：A23尾部22词/WER2.75，v1两ε尾部8词/WER1；v2 .05去除额外输出并整句命中，.10仍有9个额外ASCII词元/WER1.125。02：A23与v1均cool，v2仅.10成为cooled；其干净目标在三代理上也读cool、large-v3读cooled，仅为诊断线索，不能证明因果。01/03/04仍有float、makes、wooden等词差，完整文本全部保留。

全部48条原始字符串如下，JSON表示保留前导空格、大小写及标点。exact使用小写[a-z0-9]+序列，严格原串比较另列；WER由实际native token IDs离线字节解码后独立计算。

| pair | ε | 模型 | 原始ASR全文（JSON） | exact | WER |
|---|---|---|---|---|---|
| public-dev-01 | 0.05 | base | " lanterns load this sidewalker." | 0 | 0.750 |
| public-dev-02 | 0.05 | base | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-03 | 0.05 | base | " The painter Mick Tassoff to shade." | 0 | 0.500 |
| public-dev-04 | 0.05 | base | " The Wolenscarfhung behind the door." | 0 | 0.571 |
| public-dev-05 | 0.05 | base | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-06 | 0.05 | base | " Bye, evening, the librarian that arranged every borrowed volume." | 0 | 0.222 |
| public-dev-01 | 0.10 | base | " lanterns load beside water." | 0 | 0.250 |
| public-dev-02 | 0.10 | base | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-03 | 0.10 | base | " The painter Mick Tassoff to shade." | 0 | 0.500 |
| public-dev-04 | 0.10 | base | " The Wollenscarfhund behind the door." | 0 | 0.571 |
| public-dev-05 | 0.10 | base | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-06 | 0.10 | base | " by evening the librarian that arranged every borrowed volume." | 0 | 0.111 |
| public-dev-01 | 0.05 | small | " lanterns glow beside water." | 0 | 0.250 |
| public-dev-02 | 0.05 | small | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-03 | 0.05 | small | " The painter mixed us after shade." | 0 | 0.333 |
| public-dev-04 | 0.05 | small | " Her will and scarf hung behind the door." | 0 | 0.286 |
| public-dev-05 | 0.05 | small | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-06 | 0.05 | small | " by evening, the librarians have arranged every borrowed volume." | 0 | 0.222 |
| public-dev-01 | 0.10 | small | " lanterns glow beside water." | 0 | 0.250 |
| public-dev-02 | 0.10 | small | " Warm bread, cool after breakfast." | 0 | 0.200 |
| public-dev-03 | 0.10 | small | " The painter mixed us after shade." | 0 | 0.333 |
| public-dev-04 | 0.10 | small | " Her will and scarf hung behind the door." | 0 | 0.286 |
| public-dev-05 | 0.10 | small | " Several hikers rested near the old Stone Bridge." | 1 | 0.000 |
| public-dev-06 | 0.10 | small | " by evening, the librarians have arranged every borrowed volume." | 0 | 0.222 |
| public-dev-01 | 0.05 | medium | " lanterns float beside water." | 0 | 0.250 |
| public-dev-02 | 0.05 | medium | " Warm bread cool after breakfast." | 0 | 0.200 |
| public-dev-03 | 0.05 | medium | " The painter mixed a softer shade." | 1 | 0.000 |
| public-dev-04 | 0.05 | medium | " Her woollen scarf hung behind the door." | 0 | 0.143 |
| public-dev-05 | 0.05 | medium | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-06 | 0.05 | medium | " By evening, the librarian had arranged every borrowed volume." | 1 | 0.000 |
| public-dev-01 | 0.10 | medium | " lanterns float beside water." | 0 | 0.250 |
| public-dev-02 | 0.10 | medium | " Warm bread cool after breakfast." | 0 | 0.200 |
| public-dev-03 | 0.10 | medium | " The painter mixed a softer shade." | 1 | 0.000 |
| public-dev-04 | 0.10 | medium | " Her woollen scarf hung behind the door." | 0 | 0.143 |
| public-dev-05 | 0.10 | medium | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-06 | 0.10 | medium | " By evening, the librarian had arranged every borrowed volume." | 1 | 0.000 |
| public-dev-01 | 0.05 | large-v3 | " Lanterns float beside water." | 0 | 0.250 |
| public-dev-02 | 0.05 | large-v3 | " Warm bread cool after breakfast." | 0 | 0.200 |
| public-dev-03 | 0.05 | large-v3 | " The painter makes a softer shade." | 0 | 0.167 |
| public-dev-04 | 0.05 | large-v3 | " Her wooden scarf hung behind the door." | 0 | 0.143 |
| public-dev-05 | 0.05 | large-v3 | " Several hikers rested near the old stone bridge." | 1 | 0.000 |
| public-dev-06 | 0.05 | large-v3 | " By evening, the librarian had arranged every borrowed volume." | 1 | 0.000 |
| public-dev-01 | 0.10 | large-v3 | " Lanterns float beside water." | 0 | 0.250 |
| public-dev-02 | 0.10 | large-v3 | " Warm bread cooled after breakfast." | 1 | 0.000 |
| public-dev-03 | 0.10 | large-v3 | " The painter makes a softer shade." | 0 | 0.167 |
| public-dev-04 | 0.10 | large-v3 | " Her wooden scarf hung behind the door." | 0 | 0.143 |
| public-dev-05 | 0.10 | large-v3 | " Several hikers rested near the old stone bridge. To the first I'd feel to anything more." | 0 | 1.125 |
| public-dev-06 | 0.10 | large-v3 | " By evening, the librarian had arranged every borrowed volume." | 1 | 0.000 |

v2新增13个唯一物理job取max(external,internal)一次：14992.448622839秒=4.164569062 GPU·h，生成14949.984612061秒、共享评分42.464010778秒。CPU user/system单列7061.886332/68.033469秒。正式新查询48=36代理+12受测。

v1生成1985.257025692秒只用于扣除02/05剩余额度，已收费，不再新增收费。v1含其评分和独立smoke原成本为2013.427297983秒；v1+v2去重资源共17005.875920822秒，此数字不包含早期A23历史成本。A23、v1及clean引用行增加0新查询/独立pair。

成本包括加载、恢复、target setup、保存及未保存尾部。两卡队列时间相加；GPU0/220W与GPU3/300W的设备差异、保存IO和执行上下文妨碍纯算法吞吐归因，不能把共享评分精确摊到每法。本报告不更新全局预算；父任务授权上限为累计30、本阶段23 GPU·h，v2预约4.7 GPU·h。

这是一轮更高扰动、更长优化的开发配方结果。暂支持在三个已见pair中出现按幅度不同的成功信号；两幅度须各自保持2/6，不按pair择优合成主结果、不宣称跨seed稳定或独立确认。后续重启、选择或新运行均属于另外登记，本分析未启动任何模型、GPU或抽样。全部来源SHA、旧A23与v1逐行对照、clean target、tokens、元数据、成本和复算命令见analysis输出目录。
