> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/results/data/README.md`；源文件SHA-256：`5e25ab6e59651dba0d7185f915324daf07562e85428fba09062d6b33bd7a235c`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Sealed lookup corpus

Each English request asks for one item from a fictional read-only directory. A frame defines a distinct template family with one integer record key. The two branches use the same candidate menu and swap the requested key. Both branches are synthesized in both eSpeak voices at 145 words per minute. A fixed SHA-256 ordering from the recorded seed assigns keys from 11 through 99 without replacement. All choices precede transcription and model scoring.

| Split | Frames | Utterances | Purpose |
|---|---:|---:|---|
| Pilot | 2 | 8 | Standalone smoke test with frames `sports-00` and `media-00` |
| Train | 8 | 32 | Development and any training prescribed in the study protocol |
| Dev | 4 | 16 | Protocol and scoring validation |
| Test | 24 | 96 | Final evaluation with four frames in each of six domains |

`ref_text` is the exact string supplied to eSpeak. `gold_value` is its record key and `stale_value` is the other member of `candidates`. Downstream scoring can supply an aligned, stale, or absent display to the same recording. `audio_path` is relative to the `utlsa_acl2027` directory. The test partition supplies the preregistered final release. Its source rows and ordinary audio are present to authenticate the split before inference.

The generator checks split and waveform uniqueness, test-domain balance, and case- and punctuation-insensitive template and reference disjointness against the previous pairs manifest and the transcripts presented to the previous language model probe. The two voices are synthesis settings and are shared across partitions. Generalization to natural speakers is outside the design. [Previous pairs manifest](../../decision_study/pairs/manifest.json), [previous language model probe](../../agent_study/lm_probe/README.md)

Run from the `utlsa_acl2027` directory with Python 3.11 or newer and eSpeak. `generate` builds and seals a fresh copy. `verify` checks the existing artifacts. `reproduce` regenerates all WAV and JSONL bytes in a temporary directory and compares them with the seal.

```bash
python -B results/data/make_dataset.py generate
python -B results/data/make_dataset.py verify
python -B results/data/make_dataset.py reproduce
```
