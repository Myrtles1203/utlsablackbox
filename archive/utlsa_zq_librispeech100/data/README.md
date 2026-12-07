> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../README.md)。
> 来源：`utlsa_zq_librispeech100/data/README.md`；源文件SHA-256：`a340c6bd48d91048b26a7f8905e9ea62ac12094f57bd6e9298252d06642f7ee8`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Frozen ordinary-speech input panel

The supplied `manifest.json` contains 100 distinct complete LibriSpeech dev-clean source recordings, 34 speakers, and 10 fixed English targets, each paired with ten different speakers. The old six development speakers are excluded. Counts by duration are short [2,5):34, medium [5,9):33, long [9,14]:33. The 32 speakers with three requests and two with two requests yield 100 requests, not 100 independent speakers. Pair methods by `pair_id` and cluster statistical intervals by `speaker_id`.

Seed 20261201 and a SHA-256 ordering of stable speaker/stratum/utterance identifiers selected sources before ASR or attack results were obtained. Sources are full utterances: no cropping, stretching, normalization, or source resampling. The original dev-clean archive had 2703 utterances/40 speakers. Removing the old six speakers and applying duration eligibility left 2081 utterances/34 speakers. One sample from each speaker/stratum was selected, then two predeclared cells were omitted (6241/medium, 1993/long). Targets rotate by speaker rank with offsets 0/3/6, giving ten examples for every target. Source WAV hashes and float32 sample hashes are retained in every record.

The targets use eSpeak 1.48.03, `en-us`, 160 wpm. Targets01–06 are intentionally reused old development targets; targets07–10 were synthesized once for this panel. No target was selected using ASR. The experiment can assess new-source performance on these fixed targets; it cannot establish arbitrary unseen-target generalization. Source duration is 2.195–13.490 seconds, total694.765 seconds.

`calibration/manifest.json` supplies the six previously seen pairs only for learning-rate selection. Their source/target bytes are preserved. They do not enter the new100 denominator. Both manifests use paths relative to their own containing directory. All supplied audio is mono16k FLOAT WAV and byte-identical to the registered experiment WAVs.

Run `python scripts/verify_inputs.py` from the checkout to check files, hashes, sample identities, counts and old/new speaker separation. This does not load an ASR model or initialize CUDA. `INPUT_SHA256.json` binds all bundled input audio and manifests.

See `source_provenance/` and `NOTICE.md` for LibriSpeech attribution and CC BY4.0. Historical protected manifests, unpublished confirmation inputs, attack outputs and host-specific execution records are not part of this portable package.
