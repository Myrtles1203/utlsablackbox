> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/data/protocol.md`；源文件SHA-256：`888cef25a8ddfe9234d8542e91f9794db6b9d4604e1a403bdf59622c3500901f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Public development data protocol — fixed before acquisition/selection

This is CPU-only preparation for Module A public development, following the development rules in `utlsa_acl2027/A模块重设计_20261128.md`. It is not a confirmation dataset or an inference release. Only LibriSpeech **dev-clean** is acquired/extracted. No test partition or original synthetic confirmation audio is acquired, extracted, modified, or used for development. Old development and original 60-pair text banks/manifests may be read solely for the requested input-text collision audit.

## Acquisition and full-segment eligibility

First search the existing workspace and common local data/dataset caches for a reusable dev-clean archive or extracted corpus. If none is found, download the official OpenSLR SLR12 dev-clean archive, retaining its URL, acquisition log, original compressed bytes, SHA256, and the official published MD5. The official resource page identifies CC BY4.0; preserve the archive's license/attribution metadata. Do not follow test download links. A mirror listed by the official resource page is an authorized source of these same bytes.

Use whole corpus utterances. Read each dev-clean FLAC header and supplied transcript only; no cropping, VAD, ASR, language model, recognizability/quality ranking, attack output, human listening score, or target-conditioned optimization. Eligibility requires a unique stable LibriSpeech utterance ID with its reference transcript, mono 16 kHz audio, 2–14 inclusive seconds, and reference text not equal to any of the six fixed target strings under lowercase `[a-z0-9]+` token normalization. A source reference identical to a target is excluded by that text rule before drawing. Record every corpus utterance, its duration/format and eligibility or explicit exclusion reason; preserve the entire eligible list sorted by stable ID and its hash.

The disjoint strata are **short [2.0,5.0)**, **medium [5.0,9.0)**, and **long [9.0,14.0]** seconds, based on exact integer frame counts divided by16000. Thus5.0 belongs only to medium and9.0 only to long;14.0 is eligible. Retain all samples of each selected utterance; conversion is lossless FLAC decoding and mono16k FLOAT WAV writing, with no trim, time stretch, normalization, clipping, or resampling of an already mono16k source.

## Fixed six-item selection and target assignment

Use integer seed **20261128**. Within each stratum, rank every eligible utterance by `(SHA256(UTF-8("20261128" + NUL + stratum_name + NUL + utterance_id)), utterance_id)` ascending. This is a seed-indexed deterministic permutation, not a claim of probability sampling or IID population representativeness. Traverse strata in the fixed order **short, medium, long**. Within each, accept the first two ranked records whose speaker has not already been accepted anywhere. Log every visited/selected or speaker-collision-skipped record. The six selected records must have six distinct speakers. If any stratum cannot meet the quota, stop and report metadata infeasibility; do not substitute another partition or change rules after output.

Assign pair IDs `public-dev-01` through `public-dev-06` in traversal/acceptance order. Assign target IDs `public-target-01` through `public-target-06` in that same order, using the immutable `targets.json` texts. The six targets are ordinary neutral English, with exactly4,5,6,7,8,9 words under the stated tokenizer. They were authored before source acquisition/selection and before any new model output. They are a fixed development set, not a random target population. All methods may receive both target text and target recording. Keep the target text/voice/recording fixed regardless of later recognizability or attack outcome.

## Fixed target recording recipe

Use installed eSpeak, **voice en-us for all six**, at **160 words/minute**, with default remaining options. Preserve the original eSpeak WAVs and exact command arrays. Convert as in project `prepare.py`: PyAV `AudioResampler(format="flt", layout="mono", rate=16000)`, decode, flush, concatenate, then SoundFile mono16k `FLOAT` WAV. Record engine executable/version, library versions, original/converted waveform hashes, little-endian float32 sample hashes, samples and durations. No target replacement or reroll.

## Provenance, duplicates, and output interface

The final `manifest.json` has `records`, exactly six objects with absolute `source_path` and `target_audio_path`, `pair_id`, `target_id`, fixed `target_text`, exact supplied `source_reference`, `speaker_id`, original utterance/chapter IDs, source/target samples/durations, stratum, seed/rank, all audio and text hashes, URLs, and source FLAC identity. Preserve the original source FLACs and a source manifest linking back to the official archive.

Compare the six source reference and six target strings against old development input manifests and the original synthetic 60-pair text bank/manifests only. Report exact raw UTF-8 SHA and normalized token SHA matches, internal matches, and optional descriptive near-overlap warnings. An overlap is reported and retained for root review; no ASR results or old test output is read, and no source is silently replaced. Do not modify old confirmation data. Selected-source and target WAV hashes are also compared with available input-manifest audio identities where provided; no old audio decode is required.

Save acquisition, extraction, selection, waveform generation, collision checks, command invocations, actual process CPU/wall times, and a final artifact hash inventory. All writes remain under `public_benchmark/data/`. CPU download/processing cost is separate from GPU accounting. No model loading, GPU initialization, attack generation, scoring, global-budget edit, or new confirmation-split selection is authorized by this data script.
