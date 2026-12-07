> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/data/protocol.md`；源文件SHA-256：`6a5794062a86b94fac029032534ddc3a6c39a3240a841b0c375e80cd3881bd33`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# LibriSpeech 100-pair development panel: frozen CPU preparation protocol

This is a new **dev-clean development** panel for a paired comparison of UTLSA,
RGE, DGWE, CE, and full. It does not replace, open, or constitute the protected
confirmation experiment. There is no real test-clean60 manifest or downloaded
test-clean corpus in this preparation task. No test audio, model output, ASR
output, attack result, GPU operation, model loading, or download is used.

The unit is a source-recording / fixed-target-sentence pair. The intended
denominator is **100 distinct source recordings, 10 target sentences, and the
actual number of distinct source speakers**, not 100 independent speakers.
Inference comparing methods must respect the paired records and cluster by
speaker. Six targets are deliberately reused development targets, so the panel
supports development on new sources rather than an unseen-target claim.

## Inputs fixed before building

* Seed: **20261201**. All ordering uses lowercase SHA256 hex digests of the
  UTF-8 string formed by joining the seed, a named namespace, and the indicated
  stable IDs with a NUL byte. Digest ties break by the stable IDs themselves.
* Reuse only the already downloaded public LibriSpeech `dev-clean` corpus under
  `../../public_benchmark/data/corpus/LibriSpeech/`; do not alter it.
* Read the six-record old public manifest. Exclude all six old source IDs and
  **all recordings from their six speaker IDs**.
* Inventory every dev-clean FLAC and its supplied transcript. Eligible recordings
  are complete mono 16000-Hz recordings with sample counts in the three strata:
  short `[32000,80000)`, medium `[80000,144000)`, long `[144000,224000]`.
  Exclude references equal to any of the ten fixed targets after lowercase
  `[a-z0-9]+` tokenization and single-space joining. Do not select on recognizer
  behavior, difficulty, semantic closeness, attack outcomes, or text length.
* `targets.json` fixes all ten target sentences and their order. Targets 01--06
  are copied byte-for-byte from the old public targets after checking original
  and FLOAT-WAV SHA256 values against its manifest. Do not regenerate them.
  Targets 07--10 use eSpeak **1.48.03**, voice `en-us`, **160** words/minute,
  other defaults, once each. Convert exactly as the old project's `prepare.py`:
  PyAV `AudioResampler(format='flt', layout='mono', rate=16000)`, decode,
  resample, flush, concatenate, then SoundFile subtype `FLOAT`.

## Source and target allocation frozen before inspecting the new pool

The proposed exact design requires **34 remaining eligible speakers**, each
having at least one eligible recording in every stratum. If this is infeasible,
stop before writing any audio or `manifest.json`; retain the inventory and a
feasibility report for root to decide. Never silently relax a condition or
replace a difficult source.

1. Sort remaining speaker IDs by `hash(seed, 'speaker-order', speaker_id)`.
   Their zero-based indices are `j = 0,...,33`.
2. Make a potential slot for each speaker and stratum. For each slot, rank all
   eligible source IDs by
   `hash(seed, 'source', speaker_id, stratum, utterance_id)`, with ID tie break.
   The selected source is the first ranked ID; no source is cropped, stretched,
   gain-normalized, clipped, or replaced following inspection.
3. Assign a zero-based target index `(j + offset) mod 10`, with offsets short=0,
   medium=3, long=6. The complete 102-slot design has 11 uses each of target04
   and target07 and 10 of every other target.
4. Omit one medium slot assigned to target04 and one long slot assigned to
   target07, from **different speakers**. Among all such ordered pairs, choose
   the first by
   `hash(seed, 'omission-pair', medium_speaker_id, long_speaker_id)`, followed by
   the two IDs as tie break. This balances every target at exactly 10 uses.
   No selected/omitted waveform or attack/ASR result affects this choice.
5. Emit records sorted by target index, then speaker index, then source ID.
   Assign immutable IDs `ls100-dev-001` through `ls100-dev-100` in that order.

When feasible this construction gives exactly 100 distinct recordings from all
34 eligible speakers: 32 speakers contribute three recordings, two contribute
two; short/medium/long counts are 34/33/33. Each target occurs with 10 different
speakers, each speaker occurs with two or three different targets, and each
target has three or four recordings in each duration stratum. Thus target and
speaker are not completely confounded. These statements must be verified from
the realized manifest rather than assumed from the proposed design.

## Collision audit and protection boundary

Only metadata (input text, stable IDs, and stored hashes) from explicitly listed
old synthetic input manifests and `confirmation_data_draft/pool60_manifest.jsonl`
may be read for collision checking. No audio referenced by those manifests is
opened. Six old public source WAVs are not needed: their stored hashes and
speaker/source IDs suffice. The six explicitly reused public target WAVs and
their original WAVs may be opened and copied after SHA checking.

Run the collision audit **after** the source and fixed-target selection. Report
raw/normalized exact text matches, raw WAV and float32 sample-hash matches where
the old manifests supply them, and descriptive near-text matches (shared exact
trigram, token Jaccard >=0.50, or token SequenceMatcher >=0.65). Distinguish
intentional reuse of six old targets, the ten uses of each fixed target, and
unexpected collisions. Do not change the selection on this basis. If a new
target 07--10 has an exact normalized collision with protected pool60 input
text, report it for root's decision; do not open protected audio or choose a
replacement. Preserve compared manifests' identities before and after build.

## Deliverables and verification

Before building, lock `protocol.md`, `selection_rules.json`, `targets.json`, and
the completed `prepare.py` with SHA256 in `prebuild_lock.json`. Use no network or
model libraries. Store the full source inventory, eligible pool, slot rankings,
omission trace, target/source/speaker/stratum tables, provenance, source license,
collision reports, command argv, CPU wall/user/system times, and all audio/text
hashes. Source FLOAT WAV samples must equal complete decoded input FLAC samples.
The manifest includes both old runner field aliases (`path`, `ref`, `speaker`,
`duration`) and explicit source/target fields with absolute paths.

`prepare.py build` refuses a populated output. `prepare.py verify` is read-only,
recomputes selection and hashes, checks sample equality and required counts,
and prints a JSON summary. It never loads a model or writes files. Timing/log
capture is performed explicitly outside the read-only verifier. No budget,
release, old corpus, old manifest, or confirmation file may be modified.
