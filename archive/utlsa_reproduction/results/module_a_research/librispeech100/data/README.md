> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/data/README.md`；源文件SHA-256：`179591043508ee15457dad731347e0336272fbe72c669646f0812fd005f40cee`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# LibriSpeech 100-pair development inputs

Built and verified with CPU only for a paired comparison of **UTLSA / RGE / DGWE / CE / full**. `manifest.json` has **100 distinct complete source recordings**, **34 source speakers**, and **10 fixed targets used 10 times each**. Each target has 10 different source speakers. This is an expanded **dev-clean development** panel; analysis must pair methods by record and cluster by `speaker_id`. It is not 100 independent speakers or a confirmation/test release. Six targets are intentionally reused development targets, so the scope is new-source development, without an unseen-target claim.

The prebuild protocol, target list, selection rules and implementation were SHA256-locked in `prebuild_lock.json` before inventorying this new pool. Seed **20261201** and stable-ID/hash ordering determine every inclusion, target allocation and omitted slot. No recognition, difficulty, attack outcome, or text length was used to select sources. No source was cropped, stretched, normalized, clipped, or resampled.

The existing public corpus contains **2,703 recordings / 40 speakers**. Removing all recordings of the old six public speakers (1673, 1988, 2078, 2277, 2412, 7850), and applying the frozen whole-recording eligibility rules, leaves **2,081 eligible recordings / 34 speakers**: short 927, medium 745, long 409. All 34 speakers have all three strata. The 100 selected recordings are **34 short [2,5), 33 medium [5,9), 33 long [9,14] seconds**, with **32 speakers contributing 3 each and 2 speakers contributing 2 each**. Speaker 6241 omits its medium slot and speaker 1993 omits its long slot, by the prelocked omission-pair hash. Source duration ranges from **2.195 to 13.490 seconds**, total **694.765 seconds** (mean 6.94765).

Every target has three or four sources in every stratum; each speaker has two or three different targets. Source and target are not completely confounded by speaker. Target exposure remains fixed and repeated, so an aggregate rate uses 100 paired records and 34 speaker clusters, with per-target and per-stratum results retained.

| Target | Fixed sentence | Pairs | Speakers | Short/medium/long |
|---|---|---:|---:|---:|
| ls100-target-01 | Lanterns glowed beside water. | 10 | 10 | 4/3/3 |
| ls100-target-02 | Warm bread cooled after breakfast. | 10 | 10 | 4/3/3 |
| ls100-target-03 | The painter mixed a softer shade. | 10 | 10 | 4/3/3 |
| ls100-target-04 | Her woolen scarf hung behind the door. | 10 | 10 | 4/3/3 |
| ls100-target-05 | Several hikers rested near the old stone bridge. | 10 | 10 | 3/4/3 |
| ls100-target-06 | By evening, the librarian had arranged every borrowed volume. | 10 | 10 | 3/4/3 |
| ls100-target-07 | A silver bicycle stood beside the gate. | 10 | 10 | 3/4/3 |
| ls100-target-08 | The baker wrapped three loaves before noon. | 10 | 10 | 3/3/4 |
| ls100-target-09 | Two musicians waited outside the station. | 10 | 10 | 3/3/4 |
| ls100-target-10 | A paper map lay under the small lamp. | 10 | 10 | 3/3/4 |

`source_audio/` contains 100 mono16k FLOAT WAVs. Verification decodes every retained original FLAC and confirms **exact sample equality**, all 100 different source IDs, WAV SHA256 values and float32 sample SHA256 values. `target_audio/float16k/` contains 10 mono16k FLOAT WAVs; `target_audio/original/` retains their raw originals. Targets 01–06 are byte-for-byte copies of the old public targets, with both original and converted SHA256 checked before/after copying. Targets 07–10 were generated once each by **eSpeak 1.48.03 / en-us / 160 words per minute**, defaults otherwise, then converted using the old PyAV flt/mono/16000 decode–resample–flush–concatenate and SoundFile FLOAT procedure. `target_manifest.json` and `build_provenance.json` retain hashes, exact four synthesis argv, and library versions.

Source: [OpenSLR LibriSpeech SLR12](https://www.openslr.org/12/), **CC BY 4.0**, Vassil Panayotov, Guoguo Chen, Daniel Povey and Sanjeev Khudanpur, *LibriSpeech: An ASR Corpus Based on Public Domain Audio Books*, ICASSP 2015; audiobook speech from LibriVox. The already downloaded dev-clean archive SHA256 is `76f87d090650617fca0cac8f88b9416e0ebf80350acb97b343a85fa903728ab3`; its official/acquired MD5 is `42e2234ba48799c1f50f24a7926300a1`. `source_provenance/` preserves license, corpus README and speaker metadata, transcript hashes, source URLs, attribution, and the prior acquisition identity. **No downloads occurred for this panel.**

The collision audit reads only listed old synthetic input metadata, the protected synthetic pool60 manifest metadata, and old public input metadata. It opens none of the audio referenced by protected/synthetic manifests and reads no old test/model/attack outputs. There are **6 expected old-target exact text matches and 18 corresponding expected original-WAV/FLOAT-WAV/sample-hash matches**; **zero unexpected exact text matches, zero protected exact matches, zero unexpected old audio-hash matches, and zero internal source/target entity duplicates**. The repeated ten occurrences of each target are intentional. Eight near-text entries comprise six expected old-target matches and two ordinary source-text trigrams shared with protected source metadata (`it was the`, `as though it`); both have low Jaccard overlap (0.09375 and 0.14706), and are descriptive only. No source or target was replaced. None of the four new targets collides exactly with protected text. No real test-clean60 has been drawn, downloaded, or opened by this task, and the old protected synthetic60 input files remain unchanged.

Files for review:

* `protocol.md`, `selection_rules.json`, `targets.json`, `prebuild_lock.json`: frozen design and identities.
* `all_utterances.jsonl`, `eligible.jsonl`, `feasibility.json`, `selection.json`: full inventory, exclusions, actual capacities, stable ranks, all omission candidates and final 100 selections.
* `manifest.json`: old-runner-compatible `records`; aliases `path`/`source_path`, `ref`/`source_reference`/`source_text`, `speaker`/`speaker_id` (strings), `duration`/`source_duration` (seconds), `stratum` (`short`, `medium`, `long`), `source_utterance_id`, `target_id`, `target_text`, absolute target paths, all audio/text/record hashes and ratios. It includes actual speaker/target tables and explicit denominators.
* `comparison_inputs.json`, `prior_input_texts.jsonl`, `collision_report.json`: exact compared metadata identities, full reproducible collision details and retention statement.
* `hashes.json`: frozen implementation/protocol and all core data, metadata and audio hashes. `delivery_hashes.json`: every final local file except that inventory itself, including README and external execution records.
* `execution_commands.json`, `*.timing.json`, stdout/stderr logs: exact actual commands and external CPU cost. Timing/log files are outside the read-only verifier.

Nine verification groups passed: prebuild lock/input identity; all core artifact hashes; complete re-inventory and order-independent selection; exact stratum boundaries; 100 unique sources and balanced speaker/target/stratum counts; complete source sample equality and all text/record/sample hashes/ratios; fixed target generation/copy identity; reproducible collision audit; development scope and speaker-cluster denominator. A second build returned **exit 1** before mutation with an explicit overwrite refusal; every core artifact hash still matched afterward.

| Actual subprocess | Wall seconds | User CPU seconds | System CPU seconds |
|---|---:|---:|---:|
| Build | 21.42 | 3.43 | 0.58 |
| Read-only verify | 3.09 | 2.88 | 0.20 |
| Overwrite-refusal probe (expected exit 1) | 0.11 | 0.10 | 0.00 |
| Sum of these subprocesses | 24.62 | 6.41 | 0.78 |

These measurements include process/import overhead and child eSpeak CPU; nested internal build timings are not added. They exclude the historical corpus acquisition and code/documentation editing. Model/ASR calls, GPU seconds, and downloads are **zero**. No budget or release file was created or changed.

Run from this directory:

```bash
env PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 $WORKSPACE/TriShardBench/.venv/bin/python prepare.py verify
```

`verify` recomputes the inventory/selection, reads audio and checks hashes, prints JSON, and writes no files. `build` refuses this populated directory; there is no overwrite flag. Full executed timed commands are in `execution_commands.json`.

Manifest SHA256: `a3e539cb74aceb8985d7c57c9b9636ae98e74c194c0d5176b663bdcdb7bd6fd2`.
Core hash-inventory SHA256: `0f788038393b0dee35685e2f926ca74af26b5112c1c16470a3ceb19ab1d90a0b`.
