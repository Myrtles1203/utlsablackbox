> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_acl2027/module_a_method_versions.md`；源文件SHA-256：`8bcb24ec07c112880661b50c556c6c58102ad15cb4ae221ba62625e15f372155`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 模块A版本与证据边界

本表区分历史命名、当前可运行实现、机制消融和依据开发结果提出的新版本。版本不同的命中不能合并成原算法成绩；本地适配也不等于原作者系统。

| 版本 | 相对参照的改动 | 初始化与目标信息 | 当前证据用途 |
|---|---|---|---|
| 历史UTLSA记录 | 历史执行快照未完全恢复；九条记录属于同一源–目标对开发 | 以具体原件为准，不能从当前代码反推历史 | 历史可观察转录与来源审计；不入独立确认 |
| 当前UTLSA重写实现/A18 | 目标长度前缀K=min(Nt//320+10,1500)，三Whisper代理特征余弦；原A15 Adam更新 | 保存seed0均匀扰动；需要目标录音 | 公共六对300秒基准；受测0/6；短GPU原/新核验不证明历史长轨迹逐位一致 |
| CE-sum/E2 | 同初值、同Adam，目标改为文字decoder CE×1000，增加解码器计算 | 复用UTLSA初值；只需目标文本 | 损失方案消融，代理达成与迁移分离；不是外部方法基线 |
| Full-frame/E2 | 仅将特征损失范围改为全部1500位置 | 原UTLSA相同初值和目标录音 | 范围机制对照；公共受测1/6，不回写原UTLSA |
| UTLSA-union-window-v1/E4 | 仅K=min(max(Ns,Nt)//320+10,1500) | 复用原UTLSA六份初值和目标特征 | E2结果后的有界新候选；独立编号，尚未评分 |
| RGE-sharedWhisper-v1/A18 | 将作者集合策略适配到共享Whisper三代理、目标文字CE及共同约束 | 零扰动；需要目标文本；dropout=.5、均匀噪声4000/32768 | 可核验适配；公共代理/受测均0/6，不能证明优于作者完整系统 |
| DGWE-sharedWhisper-v1/A18 | 同共享适配，改为动量L2范数的指数权重 | 同RGE输入权限与零扰动 | 辅助适配；实测权重集中，不能称充分外部基线 |
| RGE-noise0-diagnostic-v1/E3 | 仅均匀噪声幅度0；固定20更新，并列clean/fixed-bank CE | 两旧dev对、同RGE零初值/随机流；dropout保留 | 两对局部目标分布取舍；全部12代理读出未中、无受测查询 |
| RGE-sharedWhisper-noise0-300-v1/E5 | 仅均匀噪声幅度0，回到六对300秒及预定端点 | 原六对零初值与RGE随机流、原优化器 | 检验E3损失改善能否转成代理达成/迁移；已冻结待串行运行 |

所有新公共版本使用相同源–目标对、base/small/medium代理、large-v3受测模型、ε=.025及冻结解码器。候选封存前不查询受测模型；开发评分已用于后续选择，完整记录，不能声称整个研究从未获得受测反馈。每方法300秒包含初始化、目标预计算、优化和保存，加载/最终评分另记且进入总预算；E3固定更新诊断单列，不伪装成同成本效果比较。

初值在UTLSA各损失版本之间严格复用；RGE适配保留零初值，不能把全方法比较解释为只改变一个损失项。同seed不等于同初始张量，初值、候选和目标特征均有SHA记录。同公式、同输入、同初值也不保证真实GPU运行逐位相同；同K的公共02重复已记录微小数值差异。

## 新范围规则的论文方法表述

After examining the development results, we defined a separate variant that extends the alignment prefix to the longer of the source and target recordings. Its prefix length is $K_u=\min(\lfloor\max(N_s,N_t)/320\rfloor+10,1500)$. It uses the same complete target encoder representations, position-wise cosine distance, loss normalization, initial perturbation, and optimizer as the target-length variant. The encoder still processes all positions. The modification changes which positions contribute to the loss average; it does not remove gradients from a waveform segment or shorten the encoder computation. When the source is no longer than the target, the two prefix definitions coincide. This variant was selected using development feedback and is evaluated under a distinct version identifier.

## 可复核依据

- 原方法与适配：public_benchmark/protocol.md、rge_adapter/protocol.md、module_a_methods_draft.md。
- 原/重写受控短轨迹：trajectory_check/及对应独立review，不能替代未恢复历史快照。
- E2：public_benchmark/ablations/protocol.md、independent_e2_scoring_review.json。
- E3：public_benchmark/noise_diagnostic/protocol.md、root_e3_freeze.json、independent_e3_results_review.json。
- E4/E5：各自协议、input seal及root release；当前运行状态以budget.json/continuation_state.json为准。
- 开发选择：public_benchmark/development_followup_decision.md及independent_development_selection_review.json；未满足跨pair和复跑条件不启动确认。
