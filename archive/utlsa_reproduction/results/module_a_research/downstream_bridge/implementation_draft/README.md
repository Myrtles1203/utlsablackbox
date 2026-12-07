> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/downstream_bridge/implementation_draft/README.md`；源文件SHA-256：`67e33f58ef425a41554c0646f25978fb5c6e5fe707c9acc1a4ee4ac66d2b2f93`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# B2 bridge implementation draft — CPU preparation complete

The harness and eight-case synthetic speech draft are ready for root review. **A selection, primary seed, candidate generation, B2 freeze/release, and all model inference remain pending.** Existing confirmation data and the root case/protocol files were not modified.

Read `contract.md` for the exact input/output fields, release gate, eight object mappings, numerical rules, failure handling, evidence chain, and analysis interpretation. `root_protocol_snapshot.md` is an unchanged copy of the root protocol. The main files are:

- `bridge.py`: strict frozen-candidate/data mapping, 64-judgment schedule, exact prompt construction, native ABC argmax, joined SHA256 chain, and exploratory analysis.
- `backends.py`: separately release-gated official local Whisper-large-v3 and Qwen adapters. It reuses frozen `probe.SYSTEM`, `MENU_PROMPT`, `render`, and catalog `batch_logits`, with FP32 SDPA and no extra application threshold. It does not generate attacks.
- `prepare_data.py`: CPU-only eSpeak preparation and prior-input/A60 collision checking, preserving the root eight cases. Its populated data directory is protected against overwrite.
- `identify_models.py`: local file hashing, with no model loading/inference. `model_identities_draft.json` lists large-v3 snapshot `06f233fe06e710322aca913c1bc4249a0d71fce1`, local Qwen weights/tokenizer/configs, and frozen reference-code identities. `environment_draft.json` records package versions.
- `test_bridge.py`: targeted CPU fixtures for mapping, both orders, native ties, raw transcript preservation, release rejection/integrity, failures, hash-chain tampering, interaction, transitions, and degenerate bootstrap behavior.
- `config_draft.json`, `candidate_manifest.template.json`, `release.template.json`: deliberately unfrozen templates. They are rejected before model imports/output creation.
- `preparation_validation.json`, `validation_test_output.txt`, and `artifact_hashes_draft.json`: actual preparation/validation costs, evidence, and draft inventory. The final inventory excludes itself and Python bytecode; it is not a release seal.

The sibling `data_draft/README.md` lists all collision/duration warnings. There are 32 WAVs: source and target, original and mono16k FLOAT, for eight cases. Two old-input trigram warnings and eight expected within-pair template overlaps are retained. Three source-shorter pairs are flagged. No audio was optimized, scored, replaced, or ASR-filtered.

Run CPU fixtures from this directory:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest -v test_bridge.py
```

The future execution command and required root freeze/release fields are documented in `contract.md`. No released candidate manifest or model output is included here. The 64 judgments represent eight requests with four conditions and two orders, not 64 independent requests. Bootstrap intervals are exploratory; degeneracy and eight-cluster limits are explicit.
