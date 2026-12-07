> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/A24_previous_current_status_at_start.md`；源文件SHA-256：`81b59934e95d545c00d562a440dbe75b16a674eda0b7cd2a5789cf3834d1c2b7`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 当前结果：A23同时间实验完成（2026-11-29）

已完成UTLSA六条2000步轨迹、原RGE同时间主比较，以及原全帧/CE两项同时间消融。所有GPU任务已停止，480次新评分完整，0失败/未知/截断；原始读出与费用独立复核PASS。

| large-v3整句命中 | 1000锚点 | 1500锚点 | 1800锚点 | 2000锚点 |
|---|---:|---:|---:|---:|
| UTLSA | 0/6 | 1/6 | 0/6 | 0/6 |
| RGE适配 | 0/6 | 0/6 | 0/6 | 0/6 |
| 全帧 | 0/6 | 0/6 | 0/6 | 1/6 |
| CE | 0/6 | 0/6 | 0/6 | 0/6 |

这些列是UTLSA更新数对应的共同时间，其他方法不固定2000步。CE三代理联合命中4/4/5/4但large-v3全零；UTLSA96次同候选重读完全一致。六对都是已见dev，全帧正例也是旧pair05，不构成新增独立成功样本。未得到可独立确认的UTLSA优势，确认集保持封存。

累计保守GPU预算21.27/24h，本阶段14.08/15h；分别余2.73/.92，预约均结清。外部GPU2竞争及CE错开启动记录完整，不作纯吞吐结论。

[最终报告](public_benchmark/A23_FINAL_REPORT.md) · [复算命令](public_benchmark/A23_REPRODUCE.md) · [费用](public_benchmark/A23_cost_reconciliation.json) · [本轮设置](public_benchmark/A23_PROTOCOL_CN.md)。更早结果保留在原stage与`experiment_log.md`，不代表当前累计预算。未来最有区分力的是固定同更新数的有效帧/全帧小型配对诊断，尚未启动。
