> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/results_e3.md`；源文件SHA-256：`c4bb00ca89832af7c2d3a08c7dee0665acc8e233c6fc09b23ae15204d25771fb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A20/E3：均匀噪声的局部优化诊断

两个已见公共开发对（03、05），固定相同零初值、随机流、三代理、dropout=.5、原RGE更新和ε=.025；唯一改变是均匀噪声幅度从4000/32768设为0。每条件20次完整更新，没有选择最优中间状态。原12条评分全部在四个候选封存后产生；没有查询large-v3。此小面板是在查看A18结果后选定，属于探索性诊断。

| 对 | 原噪声：干净CE变化 | 无噪声：干净CE变化 | 无噪声−原噪声的变化差 | 原噪声：固定bank CE变化 | 无噪声：固定bank CE变化 |
|---|---:|---:|---:|---:|---:|
|public-dev-03|-0.163261|-0.698872|-0.535611|-0.420725|-0.138741|
|public-dev-05|-0.300477|-1.288378|-0.987902|-0.196198|-0.028753|

表中为三个代理的均值，变化=after20−before0，负数为下降；三代理是同一输入的相关测量，独立输入数仍为2。干净输入和固定原增强bank分别报告，不混成一条训练曲线。每个pair、每个proxy上，无噪声条件的干净CE都下降更多；原噪声条件在原增强bank上的下降更多。

这支持一个范围很窄的解释：本两对、20步、固定dropout/更新规则下，原强噪声有利于其增强分布，却限制了干净候选目标损失的下降。不能据此认定噪声是全部失败的唯一原因，不能称为黑盒迁移增益。全部12条代理读出仍未整句命中，两条件在每代理均0/2。较低teacher-forced CE尚未转化成完整目标输出。

四候选均满足L∞容差，SNR约5.40–14.66dB。所有4×20=80更新、计划1200次优化前向/反向启动及144次额外评估前向均保留；before/after固定bank独立于优化随机流。独立review已从真实GPU调用日志、0/20状态、144条CE数值和原生token读出复算通过；该证据来自实际运行。

## 成本与可复跑入口

一个闭合GPU3作业实测343.735716秒=0.095482 GPU·h，保守结算0.10h；CPU user234.333661秒、system3.858514秒另列。包含模型加载、完整状态保存、优化、评估及12次代理读出。没有新增受测查询，没有重启或缺失。

本次实际命令（cwd public_benchmark）：

```bash
python -B noise_diagnostic/runner.py run --stage noise_diagnostic/stages/e3-draft-v2 --release root_e3_release.json
```

该stage不可重新生成或覆盖。CPU重建报告可用以下命令，它生成新的recovery编号，不运行模型：

```bash
python -B noise_diagnostic/runner.py recover --stage noise_diagnostic/stages/e3-draft-v2
```

[完整逐代理CE变化及转录](noise_diagnostic/stages/e3-draft-v2/reports/recovery-001.json) · [实际运行](actual_e3_launch.json) · [协议](noise_diagnostic/protocol.md) · [根冻结记录](root_e3_freeze.json) · [独立CPU预检](independent_noise_diagnostic_preflight.json) · [独立真实结果复核](independent_e3_results_review.json)

现有stage名称/原seal中的draft字段记录CPU准备时的状态；实际GPU前由独立root_e3_freeze.json冻结相同摘要，旧字段未被覆盖。此实验始终是开发诊断，不是最终确认。

下一项已选择的必要检查：仅将无噪声RGE条件放回全部六对、共同300秒预算，保留原RGE结果，评估代理目标能否达到及是否迁移；该后续尚未运行。不会由20步损失改善宣布基线已恢复竞争力，也不据此继续无界参数网格。
