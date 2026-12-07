> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_data_draft/pool60_README.md`；源文件SHA-256：`9790b12758c696690615559b8a35927d3a3565cd74ddcb96c79d09ae9538c668`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Curated pool of 60 — blind draft, not sealed

The current planning artifact is `pool60_manifest.jsonl`, with 60 curated synthetic source–target pairs. It combines the **immutable original 48** with **12 separately authored augmentation pairs**. The original `README.md`, `source_text_bank.json`, `manifest.jsonl`, audio, generation record, collision report, and 201-entry hash inventory remain byte-for-byte unchanged. Original pair IDs and voice assignments are preserved. The first 48 objects in the combined manifest equal the original manifest objects; augmentation audio paths use the `augmentation_12/` prefix.

The root requested this augmentation before any confirmation output, to prepare a fixed 60-item population for a later possible 48-of-60 draw without replacement. **No draw, algorithm freeze, primary-seed freeze, formal confirmation seal, or confirmation inference occurs here.** Any finite-population interval and its interpretation belong to the separately frozen sampling and analysis plan. There is no IID human-population claim or Clopper–Pearson exact-generalization claim.

All 60 items are ordinary neutral English sentences. Each source and target contains 6–10 words, and the texts differ in content. Targets are statements or ordinary questions rather than device commands. Sources were authored longer than their targets to give the target sequence room. Relative TTS duration is reported, but full-target decoding feasibility has not been tested; no ASR recognizability filter, model inference, attack, scoring, or optimization has been applied. All authored pairs are retained unchanged after comparison.

**Sixty distinct proposed scaffold labels do not establish sixty independent linguistic families.** Ten shared broad grammar clusters are declared. Every repeated declared cluster and every lexical/audio collision under the fixed audit rules is listed in `pool60_collision_report.json`. Semantic topics recur, including weather, physical environments, arts, crafts, and everyday travel. A human linguistic-family review remains necessary; this draft is marked for review and is not released.

The augmentation adds inversion with focus adverbs, substitutive choices, unconditional concessives, contrastive adjuncts, locative inversion, passive evidential raising, speaker stance, hypothetical similes, supplementary relatives, method gerunds, appearance raising, and tag questions. These are distinct pair scaffolds; they still share broader constructions with the original bank. Each bank records its scaffold descriptions and family definitions explicitly.

Only `en-us` and `en-gb` eSpeak voices are used, at **160 words/minute**, with the same voice for a pair's source and target. The original 48 keep their original SHA-ranked 24/24 assignment. Sort only the 12 augmentation IDs by `(SHA256(UTF-8 ID), ID)`; their first six ranks use `en-us` and the remaining six `en-gb`. Thus the full pool is 30/30. No random seed is involved in this voice mapping.

The audio recipe is identical across both groups: preserve the original eSpeak WAV; decode and flush a PyAV `AudioResampler(format="flt", layout="mono", rate=16000)`; concatenate; save mono 16 kHz FLOAT WAV with SoundFile. The pool contains 120 original and 120 converted WAVs. Every WAV file and every converted little-endian float32 sample array has a SHA256 recorded. The two generation records include exact commands, eSpeak executable/version, library versions, and measured CPU/wall cost. No GPU or downloads are used.

The original generation command is in `README.md` and `generation.json`. The augmentation command used from the workspace root is:

```sh
python utlsa_reproduction/results/module_a_research/confirmation_data_draft/augmentation_12/generate_augmentation.py --workspace $WORKSPACE --wall-budget-seconds 600
```

Both generators refuse existing output paths. The augmentation generator verifies every original inventory hash before and after generation. It never updates the original files. Independent reproduction requires a fresh directory containing copies of the original draft, original inventory, augmentation scripts, and augmentation text bank, and an explicit `--workspace` argument pointing to the authorized old-input corpus.

The pool artifacts are:

- `pool60_text_bank.json`: all 60 texts and family metadata, parent hashes, voice rules, unset draw/seed, and draft status.
- `pool60_manifest.jsonl`: all 60 pairs, exact audio hashes, word counts, duration ratios, and source/target paths relative to this directory.
- `pool60_collision_report.json`: the input-only audit rerun over all 120 sentences, every threshold warning, per-text old-input lexical maxima, within-pair overlaps, waveform-hash comparisons, and declared shared grammar clusters. The unchanged threshold definitions are in this file and the original README.
- `pool60_comparison_inputs.json` and `pool60_prior_input_texts.jsonl`: exact old-input allowlist/hashes and extracted text provenance. These include prior test input manifests solely for collision checking; no dev/test output, scoring result, prediction, or transcript is read. Embedded paths are never followed.
- `augmentation_12/source_text_bank.json`, `manifest.jsonl`, `generation.json`, and `audio/`: the separate twelve-pair extension and its synthesis provenance.
- `pool60_hash_manifest.json`: file sizes/SHA256 across both groups and all pool artifacts, excluding itself and Python bytecode. This is a draft inventory, not a confirmation seal.

The root must review the source text, shared clusters, lexical warnings, and duration ratios, then separately lock the final pool and preregistration, freeze algorithm and primary seed, perform any authorized sample draw, and seal the resulting confirmation inputs before inference. All inputs remain unscored and unoptimized.
