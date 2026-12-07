> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/current_status.md`；源文件SHA-256：`cbbce9c40b1c8991c7cc70de2d416fae0a55a23e12c12b39d433e53b186e8ebb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 当前进度：100例五方法已完成并收回统计，独立复算通过（2026-12-07）

UTLSA在large-v3命中63/100；全帧38/100、CE2/100、DGWE1/100、RGE1/100另1未知。2000候选+440干净对照的文字指标及全部汇总独立复算一致。主UTLSA−RGE差值逻辑范围+61至+62pp；按原协议因未知暂不算主CI，正式门槛判读不足。全帧次比较+25pp、描述性95%CI[13.58,36.42]pp；这是强开发观察，不是独立确认或纯有效帧因果归因。

ModelScope已下载固定提交`28302c1`的实际LFS统计文件。来源与17publication/18SHA256SUMS/ZIP16文件核验通过。当前上传只有statistics_only，缺真实candidate WAV/token IDs/原始seals/config与资源凭据，未冒称本地复跑执行链。RGE/DGWE代理优化近零需正对照；UTLSA平均SNR3.18dB不支持不可察觉性。

新增探索诊断：UTLSA对对应模型干净目标录音转录匹配57/85/99/72，原目标文字仍19/34/59/63；目标录音读错可解释部分不命中，不能改主指标。

外部已执行费用218.194346GPU关联h，加模块A历史28.51为246.704346h；单列导入，旧本机budget.json留作历史。本次下载/CPU分析没有GPU/ASR新增，不自动启动新实验。

[完整中文分析](librispeech100/results_returned_20261207/100例五方法结果分析_20261207.md) · [主结果图](librispeech100/results_returned_20261207/root_reanalysis/five_method_results.png) · [独立统计](librispeech100/results_returned_20261207/independent/README.md) · [成本](librispeech100/results_returned_20261207/cost/README.md) · [执行链最小缺件](librispeech100/results_returned_20261207/minimal_originals.md)

## 历史进度快照（2026-12-01；以下准备态已被本轮结果更新）

# 当前进度：100 对五方法实验已完成 CPU 准备（2026-12-01）

## 八卡运行包已上传（2026-12-01）

用户指定GitHub仓库已推送：<https://github.com/Myrtles1203/utlsablackbox>，master提交`73319d8`。独立代码、100对+旧六对、五方法、模型下载/摘要、八卡启动器和分析齐备；77组件CPU测试、实际100对CPU prepare/verify、新目录解压校验通过。没有新GPU或ASR调用，原预算未改。新服务器按仓库README安装环境/下载模型后显式run；详细交付证据见[librispeech100/portable_delivery/README.md](librispeech100/portable_delivery/README.md)。

ModelScope私有镜像也已同步：<https://modelscope.cn/datasets/myrtles/utlsablackbox>，master提交`1cfeeb0`；远端重新克隆后的225项摘要和启动计划校验通过，内容与GitHub一致。

用户选择 UTLSA、RGE、DGWE、CE、全帧。新 dev-clean 100 个源录音（34 位新说话人、10 个固定目标各10对）已封存；10 个旧六对学习率校准 stage 和一个100对 incumbent 演练 stage 已实际 CPU prepare/verify，后者有500个完整初态、500个分支、2440个预定评分槽。独立审查通过，尚无该面板的 GPU 生成或 ASR 读出；校准后必须另建正式 stage。

旧账仍28.51/30GPU·h、余1.49，未清零或增加开销。拟采用ε=.05、正式每对每方法1500秒，共208.333GPU·h生成；含旧开发校准、评分及恢复的新阶段提案230GPU·h、累计上限260，尚待用户资源决定。四卡最近检查均有外部负载，没有启动或干预他人作业。

[本轮工程与方案](librispeech100/README.md) · [输入与封存](librispeech100/data/README.md) · [CPU集成核验](librispeech100/operational/preparation_verification.json) · [独立审查](librispeech100/independent_review.json) · [预算提案](librispeech100/budget_proposal.json)

## 既有结果：A24三轮GPU实验全部完成（2026-11-29）

第一波两对×ε=.05/.10各0/2；第二波六对续跑ε=.05/.10各2/6；第三波ε=.05、fresh seed1全新Adam为2/6（03/06）。所有88次新增固定读出完整，0失败/未知/截断，全部GPU任务闭合，无活动预约。

第三波实际候选步数01..06：2051/2176/1946/2225/2320/2142，均先达到1500秒上限，不是4000步。与第二波ε=.05共同命中06，仅续跑命中05，仅fresh命中03；相同总体成功率不表示单对稳定，也不能把不同历史计算当作纯种子效应。

新初始化实测9007.774699设备秒≈2.502160GPUh，保守结算2.51。累计28.51/30GPUh，余额1.49；公共数据阶段21.32/23。当前没有自动启动的新轮次。六对为已见dev，确认面板/test未动。更大扰动下得到局部迁移正例，尚未证明原约束下相对优势，音频质量代价必须报告。

[三轮结果与费用总表](A24_progress_results_20261129.md) · [第三波原始评分](transfer_restart_v1/stages/seed1-v1/scoring/recovery-002.json) · [第三波完整运行记录](transfer_restart_v1/operational/seed1_generation_and_score_closed_20261129.json) · [第二波报告](transfer_boost_v2/results_report.md) · [预算](budget.json)
