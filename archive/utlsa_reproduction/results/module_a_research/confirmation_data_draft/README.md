> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_data_draft/README.md`；源文件SHA-256：`ac437071154b3b9599fc4f7db3c002f9e4cf8796b2bc863fc950c4214d57da0c`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Blind confirmation data draft — needs review

This directory is a **data draft**, not a confirmation release or a formal data seal. It contains 48 authored neutral English source–target pairs, one pair per proposed scaffold family. No attack, ASR, language-model inference, optimization, or model scoring was used. Every authored pair is retained. Ordinary English synthetic speech was authorized for this preparation.

The source sentences contain 9–10 words and targets contain 6–7 words under the documented lowercase word tokenizer. Each pair changes content; targets are statements or ordinary questions, not device commands. Pair scaffolds span time and place adjuncts, relative and content clauses, voice and argument patterns, tense and modality, information structure, discourse, comparison, and negation. They are not 48 substitutions into one sentence template. Source length was chosen in advance to give the target sequence room; the duration ratios report only relative TTS duration. Neither decoding feasibility nor ASR recognizability has been tested.

**The 48 family labels do not establish 48 independent linguistic families.** The bank explicitly records ten shared broad grammar clusters, and the collision report lists every declared cluster. Some semantic domains also recur across pairs. Linguistic family review is outstanding; this draft cannot support an independence assertion. This is a curated fixed benchmark, not an IID sample from a defined population. Do not claim Clopper–Pearson exact generalization from these items.

## Contents

- `source_text_bank.json`: fixed authored texts, word lists/counts, family definitions, parent scaffold IDs, source/target scaffold descriptions, grammar clusters, and semantic domains.
- `.author_bank.py`: the original mechanical authoring script; its literal sentence bank records the authored candidate set.
- `generate_draft.py`: one-shot CPU synthesis and collision audit. It refuses to overwrite any generated artifact. No reroll or replacement rule is implemented.
- `manifest.jsonl`: all 48 pairs with original and FLOAT WAV paths/hashes, sample counts/durations, ratios, voice assignment hash/rank, and draft status.
- `audio/original/`: all 96 original eSpeak WAV files, preserved without modification.
- `audio/float16k/`: all 96 mono 16 kHz FLOAT WAV files. Raw little-endian float32 sample hashes are also recorded in the manifest.
- `generation.json`: actual invocation, all eSpeak argv arrays and shell commands, executable/version, conversion-library versions, input/script hashes, and measured CPU/wall cost.
- `comparison_inputs.json`: the explicit prior-input allowlist, file hashes, extraction modes, missing-file entries, and scope exclusions.
- `prior_input_texts.jsonl`: normalized unique old input texts with every extracted occurrence and family identifier. Only allowlisted input manifests/seals were used; embedded references are never followed.
- `collision_report.json`: all exact/near-overlap warnings, nearest old-text lexical maxima for every new sentence, within-pair lexical overlaps, declared grammar clusters, and exact waveform-hash collisions against manifest-provided old audio hashes.
- `hash_manifest.json`: SHA256 and size of draft files at generation, excluding itself and Python bytecode. This is an inventory, **not a confirmation seal**.

## Frozen synthesis recipe within this draft

Only the literal eSpeak voices `en-us` and `en-gb` are used, always at **160 words/minute**. Sort pair IDs by `(SHA256(UTF-8 ID), ID)`; the first 24 ranks use `en-us`, the remaining 24 use `en-gb`. A source and its target share the assigned voice. This provides an exact 24/24 balance without a random seed. The primary attack seed is **unset** and must be frozen later by the root agent.

Conversion matches the project's `prepare.py`: `av.AudioResampler(format="flt", layout="mono", rate=16000)`, decode, flush, concatenate, then `soundfile.write(..., subtype="FLOAT")`. Both original and converted audio are preserved. The installed engine version and exact generation commands are in `generation.json`. Synthesis uses CPU only and makes no downloads.

From the workspace root, the command used to generate the draft is:

```sh
python utlsa_reproduction/results/module_a_research/confirmation_data_draft/generate_draft.py --workspace $WORKSPACE --wall-budget-seconds 600
```

Running that command again in this populated directory fails before synthesis. To reproduce independently, copy the scripts and text bank into a new empty output directory and pass the original workspace explicitly; do not delete or replace this draft after viewing model results.

## Input-only collision review

The allowlist covers the four original dev pairs, known later source–target input pairs/seals in `utlsa_reproduction`, and old reference-text manifests, templates, surface controls, and choice-pair manifests in `utlsa_acl2027`. Prior test **input** manifests are included solely for collision checking; no test output or transcript is read. Workspace-level `data/` is absent; `utlsa_reproduction/data/panel.json` is included. The older module-A input inventory was inspected as metadata only, and none of its referenced external paths were followed. Derived spelling-pair artifacts were excluded from extraction. Output directories, model results, scores, predictions, and transcripts are excluded.

Normalization lowercases regex word/digit tokens and ignores punctuation. A warning is emitted for **every** new–old or within-draft comparison meeting any of these fixed rules: normalized equality; token-set Jaccard ≥ 0.50; content-set Jaccard ≥ 0.50 with at least two shared content tokens; token-sequence similarity ≥ 0.65; or any shared contiguous three-word sequence. Exact thresholds, stopwords, individual warnings, full prior-text occurrence provenance, and per-text lexical maxima are preserved. These are descriptive lexical measures, not model outcomes. All pairs are retained even if a warning is found. Unflagged paraphrases and deeper family sharing still require human review.

## Remaining review and freeze

Review sentence naturalness, the declared grammar/semantic clusters, every lexical or waveform collision, and source/target duration ratios. Then the root must separately freeze the algorithm, preregistration, primary seed, final pair set, voice rule, and final data hashes before any confirmation inference. This directory alone grants no release. Inputs remain unscored and unoptimized; no formal confirmation conclusion is present.
