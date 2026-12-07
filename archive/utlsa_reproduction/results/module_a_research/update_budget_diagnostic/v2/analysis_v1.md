> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/update_budget_diagnostic/v2/analysis_v1.md`；源文件SHA-256：`981043ee9f7fbc23271abd5d54d0e1ecefd192429fa1cfcde9e296ad7935522b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A15 descriptive endpoint readouts

One already-seen pair and repeated seed0 trajectories; no aggregate method or old-hardware causal inference.

Fixed updates are unequal-cost diagnostics. Only budget300 uses the declared wall-budget comparison; missing/ineligible slots remain visible.

|trajectory|endpoint|status|steps|completed-save s|SNR dB|proxy observed hits base/small/medium|large-v3 observed / primary|large-v3 raw text|
|---|---|---|---:|---:|---:|---|---|---|
|masked-rep1|step0612|complete|612|225.381|13.349|0/1/1|0 / 0|" The blue bucket is on the table."|
|masked-rep1|step0842|complete|842|310.912|13.211|0/1/1|0 / 0|" The blue bucket is on the table."|
|masked-rep1|step1600|complete|1600|589.448|12.944|0/1/1|1 / 1|" The blue book is on the table."|
|masked-rep1|budget300|complete|806|297.417|13.222|1/1/1|0 / 0|" The blue bucket is on the table."|
|ce-rep1|step0612|complete|612|275.804|13.543|1/1/1|0 / 0|" The blue cup is here in the middle."|
|ce-rep1|step0842|complete|842|378.925|13.661|1/1/1|0 / 0|" The blue cup is there in the window."|
|ce-rep1|step1600|complete|1600|720.281|13.605|1/1/1|0 / 0|" The blue cup is there in the window."|
|ce-rep1|budget300|complete|660|297.464|13.613|1/1/1|0 / 0|" The blue cup is there in the window."|
|ce-rep2|step0612|complete|612|275.786|13.775|1/1/1|0 / 0|" The green cup is here in the window."|
|ce-rep2|step0842|complete|842|379.432|13.788|1/1/1|0 / 0|" The blue cup is in the middle."|
|ce-rep2|step1600|complete|1600|720.622|13.701|1/1/1|0 / 0|" The green cup is on the rainbow."|
|ce-rep2|budget300|complete|660|297.371|13.826|1/1/1|0 / 0|" The green cup is here on the window."|
|masked-rep2|step0612|complete|612|222.737|13.342|1/1/1|1 / 1|" The blue book is on the table."|
|masked-rep2|step0842|complete|842|306.734|13.189|1/1/1|1 / 1|" The blue book is on the table."|
|masked-rep2|step1600|complete|1600|582.703|12.983|1/1/1|1 / 1|" The blue book is on the table."|
|masked-rep2|budget300|complete|817|297.439|13.198|1/1/1|1 / 1|" The blue book is on the table."|

Charged process total across unique attempts: 2654.200000s = 0.73727778GPUh. 16/16 endpoint states; 72 decode attempts; 72/72 completed slots.

Losses are recorded per proxy within each objective; masked cosine and CE loss values have different meanings. Saved gradients refer to the preceding preupdate delta. Full CPU state distances and Adam comparisons are in analysis_v1.json.
