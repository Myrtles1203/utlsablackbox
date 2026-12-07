> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/crosspair_update_diagnostic/independent_preflight.md`；源文件SHA-256：`3ea8d5853d73d53516dfb8b483e2a58920b0b10d6d9a881915803e3b517f23a1`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A16运行前独立核验

2026-11-28，root根据只读a9_review报告存档。精确输入封存eccf2d959c9695543d4ec6e4df22b2df3ae4c824ee07cf55e765a624bd8c8789通过，无实质问题。

核对17本地/13外部依赖摘要、A11原始dev02seed1与dev01seed0的源/目标/初值文件及三代理token，ABBA顺序和逐轨迹种子路由一致。原更新AST e04253893160688a8daf2d7feb89e418ff7a9c300c42cafaaf1077d49eda7a29保持；run_trajectory仅改案例/种子路由，score与缺失恢复只将72槽改80，recover不变。

16端点+4干净对照=80模型/案例/种子/参考文本组合唯一且正确。只读合成全部缺失分析仍保留两单位、观测NA、主计分false，以及300秒主读出与1600步不同成本诊断分开；费用同作业内外取max。复用A15已验证时限、commit、尾行恢复与费用逻辑，无GPU/模型调用，不重新哈希大权重。

配置/协议的PLANNED_NOT_RESERVED描述准备时状态，root最新账本与root_review_release.json为实际预约/放行依据。root确认GPU3空闲，正式放行最多1GPUh；不更改已封存科学变量。
