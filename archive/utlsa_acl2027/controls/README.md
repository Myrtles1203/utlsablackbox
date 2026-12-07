> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../README.md)。
> 来源：`utlsa_acl2027/controls/README.md`；源文件SHA-256：`94838bca863fa78a305486fc9fe8f5470569b4d9a84602a9ac9343e81cecb5b8`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Clean-audio Whisper controls

## Results

On 26 November 2026, we transcribed one historical source clip and six fixed, unmodified speech recordings locally. The historical anchor is a 2.352-second `source2.mp3`. Nine historical records point to this source path and share one saved clean ASR transcript. Re-decoding the current file with each of the four checkpoints produced the same word sequence as that saved transcript. The historical records preserve the source path and ASR text. The present file's SHA-256 and the historical record hashes are in [the results](clean-asr-result.json). An archived source waveform hash and an independent human reference are unavailable for the anchor.

The six other recordings come from the frozen TriShardBench v1 pilot and have six distinct waveform fingerprints. Their reference scripts contain 78 words after normalization. The recordings use one English eSpeak voice and span three fictional task domains. The original pilot already documented normalized matches from faster-whisper-small. The one-clip control in `VoiceAssistantSecurity/clean-control-result.json` uses the same `banking_inspect` recording included here. Frozen pilot manifest（原件未收录：`../../TriShardBench/data/benchmark/trishard-v1-pilot-20261116-001/manifest.json`） · Pilot data card（原件未收录：`../../TriShardBench/docs/BENCHMARK-V1-PILOT-DATACARD-2026-11-16.md`） · [Earlier one-clip control](../../VoiceAssistantSecurity/clean-control-result.json)

| Whisper checkpoint | Anchor agreement with archived ASR words | Pilot literal exact | Pilot normalized exact | Pilot WER |
| --- | ---: | ---: | ---: | ---: |
| Base | 1/1 | 2/6 | 2/6 | 8/78 (10.26%) |
| Small | 1/1 | 5/6 | 6/6 | 0/78 (0.00%) |
| Medium | 1/1 | 5/6 | 6/6 | 0/78 (0.00%) |
| Large-v3 | 1/1 | 5/6 | 6/6 | 0/78 (0.00%) |

Literal matching compares the decoded string after trimming leading and trailing whitespace. Normalized matching compares the entire sequence of lowercase ASCII word or number tokens using `[a-z0-9]+`. WER divides the sum of per-utterance word-level Levenshtein distances by 78. The anchor's archived ASR text is used solely as a comparator for the same source. All four model runs share the same seven recordings. These measurements characterize the fixed clean inputs at the transcription stage. The Base transcript for the read-only fixture omitted the explicit read-only qualifier. [Per-recording transcriptions and scores](clean-asr-result.json)

## Reproduce

Run from the workspace root with the original directories in place. The script uses PyAV 14.2.0 to decode and resample to 16 kHz mono. Inference used the workspace's TriShardBench virtual environment with PyTorch 2.6.0+cu124, Transformers 4.51.3, CPU float32 on an Intel Xeon E5-2690 v4, and 12 intra-op threads. Decoding uses greedy English transcription without timestamps and the checkpoint's generation settings for any unset options. Weights are loaded from local safetensors files and checked against the four fingerprints in the earlier one-clip control. Replay script（原件未收录：`run_clean_asr.py`）

```bash
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false \
  TriShardBench/.venv/bin/python -B utlsa_acl2027/controls/run_clean_asr.py \
  | cmp - utlsa_acl2027/controls/clean-asr-result.json
```
