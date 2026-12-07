> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/agent_study/deerflow/methods-check.md`；源文件SHA-256：`42360f379880b67d10e4c232f7d2b61c937b32572a955ad8944dff0cf5cfdcb8`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Methods check before synthesis

Use the following verified checks to revise the brief. They take precedence over any inference from the word "joint".

1. VanderWeele and Knol equation (2) uses the additive interaction contrast `delta = p11 - p10 - p01 + p00`. For example, if `p00=10%, p10=20%, p01=30%, p11=35%`, report `delta=-5 percentage points`. The joint rate is highest in this example. An analyst must inspect all four cells to claim positive additive interaction. [Published equation](https://doi.org/10.1515/em-2013-0005)
2. Recompute on the common set of paired items with four valid observations. Report the missing cells and the share of original items retained. The resulting estimate describes the complete subset. An assumption-free sensitivity analysis bounds the contrast by giving unknown binary outcomes their extremes according to the coefficient sign. Preserve the stock and denominators of any structurally inapplicable items separately.
3. Replicate acoustic variants or prompts can share a parent seed or source utterance. Aggregate at the stated design unit, and preserve all repeated cells when using a source-block bootstrap. With only one independent source, a source-level uncertainty interval cannot be estimated from its variants.
4. A fixed application may construct its output from a rule that checks both fields; this creates final-stage interaction even if raw model decisions are equal. Attribute such an effect to the measured workflow and report model candidates and simulated application receipts separately.

Give the numeric example and its conclusion in the opening sentence. Use three short paragraphs, with author-year citations only for facts supported by the source notes.
