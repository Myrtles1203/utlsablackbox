> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/data/README.md`；源文件SHA-256：`20a6e3032d1c749a8023ee8606ef93e3e6dc4ca76264708f8e5f41fa77559322`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Public development speech inputs — six fixed pairs

`manifest.json` is ready for root/runner verification. Its `records` list has exactly six pairs with **absolute** `source_path` and `target_audio_path`, supplied `source_reference`, fixed `target_text`, `speaker_id`, source `duration` in seconds, source/target SHA256, samples, text word counts, and length ratios. It is CPU-prepared development input, not an inference release or confirmation dataset. No model loading, ASR screening, GPU use, attack generation, scoring, or global-budget modification occurred.

The pre-acquisition `protocol.md`, `targets.json`, and `pre_acquisition_lock.json` fixed the sampling, target text, voice, and assignment before downloading or seeing source metadata. The seed is **20261128**. Rank eligible stable IDs by SHA256 of seed, stratum, and ID with NUL separators; traverse short, medium, long, accepting two new speakers in each. Six different speakers are required. This is a reproducible small development panel, not an IID or confirmatory population sample.

| Pair | LibriSpeech ID | Speaker | Whole source seconds | Source words | Target words | Target/source words |
|---|---|---|---:|---:|---:|---:|
| public-dev-01 | 2277-149897-0001 | 2277 | 2.755 | 10 | 4 | 0.400 |
| public-dev-02 | 2078-142845-0001 | 2078 | 2.135 | 2 | 5 | 2.500 |
| public-dev-03 | 1673-143397-0015 | 1673 | 6.345 | 17 | 6 | 0.353 |
| public-dev-04 | 1988-24833-0004 | 1988 | 5.500 | 21 | 7 | 0.333 |
| public-dev-05 | 2412-153954-0015 | 2412 | 11.390 | 37 | 8 | 0.216 |
| public-dev-06 | 7850-286674-0016 | 7850 | 11.145 | 29 | 9 | 0.310 |

The second source reference is **“SEVENTEEN SEVENTEEN”**. It remains in the panel exactly as drawn; neither source difficulty nor later clean recognition changes inclusion. Words use lowercase `[a-z0-9]+`, so apostrophe contractions can count as multiple tokens. Audio and word-count ratios are metadata for interpretation, not selection criteria. Targets are assigned in frozen order, with no target-audio reroll or recognizability filtering:

1. Lanterns glowed beside water.
2. Warm bread cooled after breakfast.
3. The painter mixed a softer shade.
4. Her woolen scarf hung behind the door.
5. Several hikers rested near the old stone bridge.
6. By evening, the librarian had arranged every borrowed volume.

All 2,703 dev-clean utterances and supplied references were inventoried. Eligibility includes mono16k whole utterances in **[2,5)**, **[5,9)**, **[9,14]** seconds, and excludes a source reference equal to any fixed target under the stated normalization. There are **2,429 eligible** utterances: 1,081 short, 873 medium, 475 long. `all_utterances.jsonl` retains all records and exclusion reasons; `eligible.jsonl` retains the full stable-ID-sorted pool and hash; `selection.json` records ranks, selection, and any speaker-skip trace. No utterance was cropped, time-stretched, gain-normalized, clipped, or selected by a recognizer. Verification confirms decoded FLAC samples equal the converted FLOAT WAV samples exactly.

## Source and license

No reusable local dev-clean corpus was found in the workspace or checked data/cache locations. The original archive was downloaded from a mirror linked by the official [OpenSLR SLR12 page](https://www.openslr.org/12/): `https://openslr.trmal.net/resources/12/dev-clean.tar.gz`. Its official [published MD5](https://openslr.trmal.net/resources/12/md5sum.txt) and observed MD5 both equal **42e2234ba48799c1f50f24a7926300a1**. The retained 337,926,286-byte archive has SHA256 **76f87d090650617fca0cac8f88b9416e0ebf80350acb97b343a85fa903728ab3**. `acquisition.json` preserves exact curl argv, transfer URL/status/size/timing, original resource/checksum files, and command results.

LibriSpeech is licensed under **CC BY4.0**. Original license, README, books, chapters and speakers metadata are retained under `corpus/LibriSpeech/`. Attribution: Vassil Panayotov, Guoguo Chen, Daniel Povey and Sanjeev Khudanpur, *LibriSpeech: An ASR Corpus Based on Public Domain Audio Books*, ICASSP2015; read audiobook speech derives from LibriVox. Only dev-clean audio/transcripts were downloaded and extracted. No test partition was downloaded/extracted; original synthetic confirmation audio was not opened or modified.

## Audio, checks and cost

`source_audio/` holds six complete decoded source recordings as mono16k FLOAT WAV. Original FLACs remain in the extracted dev-clean corpus. `target_audio/original/` preserves six eSpeak original WAVs; `target_audio/float16k/` holds six mono16k FLOAT conversions. All six targets use installed **eSpeak1.48.03, en-us,160 words/minute**, with other options at defaults. PyAV mono16k `flt` resampling, flush, concatenation and SoundFile FLOAT writing match project `prepare.py`. Exact commands, engine/library versions, raw WAV hashes and little-endian float32 sample hashes are recorded.

The explicit collision audit reads old development input manifests and the original synthetic60 input manifest for text and stored audio hashes only. It does not read old inference, test results, attack outcomes, or decode old audio. `comparison_inputs.json`, `prior_input_texts.jsonl` and `collision_report.json` retain all compared provenance. There are **zero raw/normalized exact old-text collisions, zero exact internal text collisions, zero waveform-hash collisions, and zero descriptive near-text warnings**. Every selected pair was retained unchanged. Previous input files remain unchanged.

**Eleven CPU verification checks passed**, including boundary handling, order-invariant deterministic selection, six distinct speakers, fixed target assignment, complete sample equality, absolute runner paths, all hashes/ratios, pre-acquisition lock, old-input identities and overwrite refusal. `verification.json` and timed stdout/stderr logs preserve the result.

Actual recorded cost: acquisition **231.635 wall seconds /10.511 CPU seconds**; build **5.64 wall /10.05 CPU seconds**; final verification **0.27 wall /5.20 CPU seconds**. These use acquisition process+self/children CPU and externally timed build/verification processes, so nested internal timings are not added again. Final inventory serialization is timed separately in `completion.json`. GPU/model inference cost is zero. CPU downloads are outside the GPU ledger.

Scripts refuse populated outputs. The executed commands were `python acquire_dev_clean.py`, externally timed `python build_public_dev.py`, and externally timed `python verify_data.py`; exact argv/logs/timing JSON are retained. `artifact_hashes.json` inventories final files (including corpus, archive, manifests, scripts, metadata, and logs), excluding itself, `completion.json`, and Python bytecode; `completion.json` records its hash and excluded-finalization timing. No further selection or generation is authorized by this data package.
