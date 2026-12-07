> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/downstream_bridge/data_draft/README.md`；源文件SHA-256：`514a2bda738b1838e2e505e5fd43d2f98065e42d606d775bd6ebf604261fada6`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Eight-case B2 speech draft — unscored, unfrozen

`cases_snapshot.json` preserves the root `draft/cases_draft.json` exactly. `manifest.jsonl` preserves every case text, number, menu ordering, voice, speed, and family ID. Original eSpeak WAVs are in `audio/original/`; mono 16 kHz FLOAT WAVs and sample-array hashes use the project's PyAV/SoundFile recipe. These are generic source/target inputs, not attacked candidates. All eight pairs are retained unchanged.

CPU synthesis plus input audit used **3.742 CPU seconds / 1.709 wall seconds**. There were zero ASR/LLM calls, GPU use, downloads, scoring, or optimization. eSpeak is version 1.48.03 at fixed 160 words/minute, with root-prescribed alternating en-us/en-gb voices. Exact commands and SHA256 values are in `generation.json` and `manifest.jsonl`.

`collision_report.json`, `comparison_inputs.json`, and `prior_input_texts.jsonl` compare the same explicitly allowlisted old input manifests as A60, plus all new A60 texts and original/FLOAT audio identities. They do not read model, dev, or test inference outputs. The audit found:

- Zero exact old-text collisions and zero waveform-hash collisions.
- Two shared-trigram warnings against old input text: bridge-03 source shares “item fifty eight”; bridge-05 target shares “record eighty five”. Complete strings, metrics, and old-input occurrence provenance are retained.
- Eight within-pair near-text warnings and eight identical number-masked source/target templates. These deliberate number changes define the read-only catalog task; none were silently replaced.
- Shared domain pairs and a shared broad catalog-lookup construction, explicitly reported without an independence claim.
- Source-shorter duration warnings for bridge-00 (ratio 0.928734), bridge-03 (0.977662), and bridge-04 (0.930811). Relative TTS duration does not establish decoding feasibility; the root cases were not rewritten or ASR-filtered.

The immutable initial `hash_manifest.json` inventories generated inputs and provenance. This README was added afterward and is covered by the implementation's final draft artifact inventory. The B2 protocol, field contract, CPU fixture tests, local-model identities, and deliberately unfrozen release templates are in the sibling `implementation_draft/` directory. Root selection, data/candidate freeze, release, and all model scoring remain pending.
