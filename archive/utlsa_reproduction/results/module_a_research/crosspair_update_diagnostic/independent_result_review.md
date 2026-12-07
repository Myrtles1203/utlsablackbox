> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/crosspair_update_diagnostic/independent_result_review.md`；源文件SHA-256：`833b28886ea87d0714c283ea735cac8be016c7119330cd8a8ba9fd43d61fd1c4`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A16 独立原始复核

2026-11-28，独立只读reviewer a9_review，原始复核通过，无实质发现。

- 17个输入本地SHA、13个外部代码依赖SHA、193个候选封存引用、233个delivery引用一致。
- 80/80 token重新解码、文本、word_exact/raw_exact/WER重算一致：20 victim、60 proxy；16候选端点与4干净控制，全部完整，无截断或超时。
- 300秒和1600步均masked0/2、CE0/2；16状态/波形/Adam步数/投影/SNR核对，L∞=.02500000596，SNR12.585–15.049dB。
- 四初值与A11原件字节及张量相同，同对两方法初始波形/RNG/空Adam相同。
- 单作业max(内/外时钟)=2653.86秒=.73718333GPUh，不能相加。CPU另列。
- 旧60对清单及旧确认预登记摘要未改变。

1600步不是同成本比较（masked约583–588秒，CE约722–724秒）；本批是两个自适应选择的旧开发单元，不提供总体或稳定性证明。

输入封存eccf2d959c9695543d4ec6e4df22b2df3ae4c824ee07cf55e765a624bd8c8789。候选封存315fb87e4eef92c64af7034d243c8eb7af75fb29c6b423e2d13d09f5c8c7814e。原件[逐项分析](v1/analysis.md)。root将reviewer的原始回报归档于此，未另称进行了新GPU复跑。
