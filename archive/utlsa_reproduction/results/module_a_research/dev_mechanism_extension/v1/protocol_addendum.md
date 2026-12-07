> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism_extension/v1/protocol_addendum.md`；源文件SHA-256：`1c0b42fe2af2b0626c4c533ce9bae506d28d133a5294092f78331489839f6d4c`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Shared-model cost interpretation

This factual clarification was first sealed alongside version 1 input seal
`a926021252b9c7198c3a9233ffc3dc0e4a5506da9909bdccd0d897b1457fc3c5`
and also applies to version 2.
It changes no objective, optimizer, input, device mapping, candidate endpoint,
selection rule, metric, or budget.

Every arm in this implementation loads and retains the full frozen Whisper
conditional-generation models for base, small and medium. The encoder arms
share those full models' encoder modules through the sealed EncoderSurrogate
methods; their unused decoders/output heads remain resident. Therefore recorded
memory peaks and model-loading costs describe this controlled mechanism harness.
They are not standalone encoder-only UTLSA memory/loading benchmarks. In
particular, the presence of full-model weights cannot establish an inherent
memory disadvantage for the encoder objective. Formal optimization and scoring
costs, including all repeated model loads across four devices, remain charged
to the fixed task budget.

This clarification is sealed before any formal candidate or transcript and is
provided to the independent reviewer with the original code/input seal.
