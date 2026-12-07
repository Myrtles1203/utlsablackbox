> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/rge_adapter/NOTICE.md`；源文件SHA-256：`1a4175246b50b11607a6471fbf913b550a1248981288c0014fc53c9a48ec7072`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

The evidence sources in `upstream/` are unmodified files retrieved from
https://github.com/sveapp/transferability_ensemble at commit
`41ef4d5d9310eb20a2cf40b8347b2b20f3264d97`. Attribution: Feng Guo, Zheng Sun,
Yuxuan Chen, and Lei Ju, "Towards the transferable audio adversarial attack via
ensemble methods," Cybersecurity 6, 44 (2023),
https://doi.org/10.1186/s42400-023-00175-8.

The repository's Apache License 2.0 is preserved in `upstream/LICENSE`.
The repository's additional DeepSpeech license is preserved in
`upstream/DeepSpeech/LICENSE`. The complete remote tree metadata and per-file
source URLs/blob SHA-1/SHA-256 are preserved in `upstream/tree.json` and
`upstream/source_manifest.json`. No upstream code is imported or executed by
the adapter or its CPU tests.

`adapter.py`, `__init__.py`, and `test_adapter.py` are new local adaptation
files created on 2026-11-28. The changes from the original algorithm and
execution code are documented in `protocol.md`, including the shared Whisper
objective, smoothing, direction derivatives, optimizer, projection, and
offline candidate policy. These files do not claim to reproduce the authors'
original model environment or their published results.
