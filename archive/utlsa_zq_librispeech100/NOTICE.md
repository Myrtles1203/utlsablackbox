> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_zq_librispeech100/NOTICE.md`；源文件SHA-256：`9c9b2cb4272ca82b734215c9b3954ec9521b51900c78bc2ca6e9a58fb68f7d20`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Sources and attribution

New algorithm, runtime and analysis implementation: this project's contributors,
2026. The shared-Whisper ZQ implementation is an adaptation of the ideas in
Fang et al., *Zero-Query Adversarial Attack on Black-box Automatic Speech
Recognition Systems* (CCS2024), https://doi.org/10.1145/3658644.3670309 .
It is not author code, not endorsed by the authors, and does not reproduce their
reported experiment without the differences described in `docs/PROTOCOL.md`.

The frozen inputs, model metadata, dependency pins and model acquisition script
come from the user's prior portable UTLSA project, source commit
`73319d81a492f52602d9fb77f94784b0d28e0cd3`,
https://github.com/Myrtles1203/utlsablackbox . Historical reference statistics
come from ModelScope commit`28302c1d100f61c3421559f5fa989641a3ec9a11`;
see `reference_results/PROVENANCE.json` for source and distributed hashes.

LibriSpeech data are CC BY4.0; original attribution/license files are preserved
in `data/source_provenance/`. TTS target construction and input identities are
in the frozen manifests. Model weights are not distributed. Whisper metadata
and tokenizer resources retain the upstream OpenAI/HuggingFace provenance;
downloaded weights are subject to their own upstream terms. No third-party
audio or model resource is relicensed by this package.
