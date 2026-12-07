> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/crosspair_update_diagnostic/v1/analysis.md`；源文件SHA-256：`9dd5effcaf5d803e5edd6f04cfdde31682eef64cbdcc98ae285b25f88009b728`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A16 cross-pair development readouts

Two adaptive existing development units, dev-02 seed1 and dev-01 seed0, with one trajectory/arm. Neither independent confirmation nor evidence of a population advantage.

Primary comparison: budget300 with completed-save cap and failures retained. Step1600 is a separate matched-update diagnostic and is not a same-cost comparison.

|pair/seed|endpoint|arm|status|steps|completed-save s|large-v3 observed / eligible hit|raw text|
|---|---|---|---|---:|---:|---|---|
|dev-02/s1|step0612|masked_encoder|complete|612|223.518|0 / 0|" The white moon is over the trees."|
|dev-02/s1|step0842|masked_encoder|complete|842|308.651|0 / 0|" The white moon is over the trees."|
|dev-02/s1|step1600|masked_encoder|complete|1600|587.756|0 / 0|" The white moon is over the hills."|
|dev-02/s1|budget300|masked_encoder|complete|812|297.404|0 / 0|" The white moon is over the trees."|
|dev-02/s1|step0612|decoder_ce|complete|612|276.791|0 / 0|" The gripe soon is about to heal."|
|dev-02/s1|step0842|decoder_ce|complete|842|381.946|0 / 0|" The drive soon is over the trees."|
|dev-02/s1|step1600|decoder_ce|complete|1600|722.008|0 / 0|" The ripe saloon is over the wheel."|
|dev-02/s1|budget300|decoder_ce|complete|657|297.553|0 / 0|" The NWIME Zoom is about to begin."|
|dev-01/s0|step0612|decoder_ce|complete|612|274.305|0 / 0|" A small bird is in the garden."|
|dev-01/s0|step0842|decoder_ce|complete|842|379.380|0 / 0|" A small bird is in the northern."|
|dev-01/s0|step1600|decoder_ce|complete|1600|723.670|0 / 0|" A small bird is in the northern."|
|dev-01/s0|budget300|decoder_ce|complete|663|297.641|0 / 0|" A small boat is in the northern."|
|dev-01/s0|step0612|masked_encoder|complete|612|222.851|0 / 0|" A little boat is in the river."|
|dev-01/s0|step0842|masked_encoder|complete|842|306.777|0 / 0|" A little bird is in the river."|
|dev-01/s0|step1600|masked_encoder|complete|1600|582.587|0 / 0|" A little boat is in the river."|
|dev-01/s0|budget300|masked_encoder|complete|817|297.514|0 / 0|" A little bird is in the river."|

Scores: 80/80 complete, 80 attempted. Unique process charge: 2653.860000s.

Within-pair state/gradient/Adam distances are descriptive. Loss scales differ by objective. No newly observed score changes inclusion or selects an endpoint.
