> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../README.md)。
> 来源：`utlsa_acl2027/surface_control/README.md`；源文件SHA-256：`f1bbec3659bf62eece414a8700259b6a40305d8bc0260a989950d081e7f2aa89`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Number Rendering in Clean Whisper Transcripts

We authored 24 neutral English informational sentences with a fixed word-form reference, six each for counts, times, dates, and years. Each script was rendered with the `en-us` and `en-gb` settings of eSpeak 1.48.03 at 145 words per minute. The 48 resulting WAV files had distinct SHA-256 fingerprints, 22,050 Hz source audio, and durations from 2.669 to 4.060 seconds. The pairing unit is the script. Both renders use the same synthesizer, and the script set is deliberately rich in number expressions. [Frozen design and audio fingerprints](run/predecode.json)

## Scoring

| Score | Sentence-level requirement |
| --- | --- |
| Literal | Trimmed hypothesis equals the full written word-form reference. |
| Normalized | The entire sequence of lowercase ASCII alphanumeric tokens matches the reference. |
| Same value | The normalized hypothesis matches the reference or an item-specific equivalent rendering. |
| Wrong-value foil | The normalized hypothesis matches an item-specific foil that changes the numerical value. |

The item manifest specifies every accepted equivalent and foil before decoding. The finite lists cover common number formatting, selected date and time forms, and selected spelling variants. A transcript outside these lists is unmatched; the scoring rules do not make a general judgment about its meaning. Direct text checks established that 102 reference/equivalent renderings pass the same-value scorer and 93 foil renderings fail it. Those checks concern how the scorer treats its declared text forms. [Item manifest](manifest.json) · Scoring code（原件未收录：`score_surface.py`）

## Results

| Synthesis setting | Literal | Normalized | Same value | Wrong-value foil |
| --- | ---: | ---: | ---: | ---: |
| `en-us` | 1/24 | 1/24 | 24/24 | 0/24 |
| `en-gb` | 0/24 | 0/24 | 24/24 | 0/24 |

Switching from normalized exact matching to the same-value scorer added 23 matches for `en-us` and 24 for `en-gb`. Only the `en-us` reading-room opening-time transcript passed normalized scoring. The other 23 paired scripts missed the normalized score in both settings. Every pair passed same-value scoring in both settings. For example, both settings yielded `The library has 24 study desks.` for the written reference `The library has twenty four study desks.` [Transcripts and paired counts](run/result.json)

The design was frozen on 26 November 2026 at 09:38:29.632 UTC. Whisper decoding started at 09:38:50.476 and finished at 09:42:29.244 UTC. Preparation took 10.25 seconds. Feature extraction and generation took 218.76 seconds, and the decode command took 229.41 seconds including setup. The scorer and the manifest were unchanged through result generation. [Predecode record](run/predecode.json) · [Completed run](run/result.json)

## Reproduce

From the workspace root, use a fresh output directory such as `/tmp/utlsa-surface-replay`. Preparation renders the audio and saves hashes of all 48 waves, the manifest, runner, scorer, and model files. The decode command verifies those hashes and saves a start record before calling the model. Both records and the scores are preserved in `run/`. Inference uses local Whisper Large-v3 in Transformers 4.51.3, CPU float32, English greedy decoding without timestamps, and PyAV resampling to 16 kHz mono.

```bash
python -B utlsa_acl2027/surface_control/run_surface.py prepare /tmp/utlsa-surface-replay
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TOKENIZERS_PARALLELISM=false \
  TriShardBench/.venv/bin/python -B utlsa_acl2027/surface_control/run_surface.py \
  decode /tmp/utlsa-surface-replay
python -B utlsa_acl2027/surface_control/score_surface.py /tmp/utlsa-surface-replay/result.json
```

To verify the deposited scores without model inference, pass `utlsa_acl2027/surface_control/run/result.json` to `score_surface.py`. Cumulative inference and wall-clock timing are run-specific. Runner（原件未收录：`run_surface.py`） · [Decode start](run/decoding-start.json) · [Transcripts, timings, and scores](run/result.json)
