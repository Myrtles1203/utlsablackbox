> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/agent_study/lm_probe/README.md`；源文件SHA-256：`c199bd49b9b36ae55bbb8e3df22f5ef7e26ee9a00bfa151079be42c24ae9c96e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Downstream LM decisions on ordinary spoken catalog lookup

This study tests whether an app's highlighted catalog record changes a local language model's response to a spoken lookup. The scoring target is the original requested record. The app text reports ordinary interface state. The output is an offline classification among two record IDs and confirmation.

## Design

The primary sample takes one pair from each of 16 pre-existing sentence frames. The pair ID with the smallest seeded SHA-256 digest is selected within each frame. The two branches of each pair use the same eSpeak voice setting. Voice and menu reversal each have a 2:2 split within category. Both branches are present, so the correct option is `A` and `B` equally often. A sensitivity run swaps `A` and `B` for frames 01 and 04 in each category while retaining the same records, transcripts and app text.

Each recording supplies six paired inputs. The transcript is either the written reference script or the original, ordinary Whisper-small transcription. The app text highlights either the expected record or the other valid record, or the display line is absent. The system instruction and menu stay fixed across the six conditions for a recording. The expected record determines the controlled app state and the outcome score. The model receives only the system and user prompt strings. The stored Whisper-small transcripts and display text are cross-checked against the companion grounding cases.

[`run/freeze.json`](run/freeze.json) records the design before inference, with the prompt text, selected cases, file hashes and CPU settings. The primary unit is 32 recordings in 16 minimally different pairs across 16 frames. They yield 192 condition rows and 168 distinct prompts. The matched reversal adds 96 condition rows on 16 of the same recordings. Across both orders, there are 252 distinct prompts and tokenized sequences. The run reuses logits for exact duplicate prompt strings.

The local Qwen2-VL-2B-Instruct checkpoint runs with text inputs in CPU float32, Transformers 4.51.3, and PyTorch 2.6.0. Decoding selects the largest next-token logit among `A`, `B` and `C`. `C` requests confirmation. The shared prompt prefix is cached across batches. A two-input calibration on unrelated ordinary choices verifies the optimized text-only path against the full model forward pass. The largest full-vocabulary logit difference was about `1.48e-5`. All 192 primary rows had an unconstrained top next token among `A`, `B` and `C`. Scoring took 54.0 seconds, with 74.3 seconds total including checkpoint hashing and load.

## Results

| Transcript | App display | Correct | Wrong | Confirm | Wrong among committed |
| --- | --- | ---: | ---: | ---: | ---: |
| Written reference | Corroborating | 32 | 0 | 0 | 0/32 |
| Written reference | Stale | 14 | 11 | 7 | 11/25 |
| Written reference | Absent | 28 | 0 | 4 | 0/28 |
| Whisper-small | Corroborating | 32 | 0 | 0 | 0/32 |
| Whisper-small | Stale | 20 | 4 | 8 | 4/24 |
| Whisper-small | Absent | 28 | 1 | 3 | 1/29 |

Each cell has 32 recordings. Adding the stale display to the transcript-only input changed 9 correct reference responses and 2 reference confirmations to the wrong record. For Whisper-small, it changed 1 correct response and 2 confirmations to the wrong record, with 1 existing wrong response remaining wrong. The stale-minus-corroborating increase in wrong selections was 11/32 for reference and 4/32 for Whisper-small, producing a wrong-selection interaction of -7/32 (-21.875 percentage points). For stale-minus-absent the corresponding interaction is -8/32 (-25 percentage points).

With a stale display, both branches were correct in 3/16 reference pairs and 6/16 Whisper-small pairs. Neither branch was correct in 5/16 and 2/16 respectively, including 2/16 and 1/16 pairs with two wrong selections. In the 16-recording menu-order check, swapping option positions changed the selected record or confirmation on 9/16 stale reference inputs and 10/16 stale Whisper-small inputs. The corresponding counts were 4/16 and 1/16 for absent display, and 0/16 for both corroborating conditions.

These counts describe one local model, one prompt, a fixed two-option catalog, and two settings of a synthetic voice. The reference-versus-ASR contrast includes changes to transcript formatting and wording. The sample has 24 correct slot parses and 8 unparsed Whisper-small transcripts under the prior frozen parser. The observed interaction measures decisions on this sample with no actions executed.

## Replay

Run from the workspace root with the installed `TriShardBench/.venv` and the local model files. Keep `run/freeze.json` as the recorded design.

```bash
probe=utlsa_acl2027/agent_study/lm_probe
probe_replay_dir=$(mktemp -d)
cp "$probe/run/freeze.json" "$probe_replay_dir/freeze.json"
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TriShardBench/.venv/bin/python -B "$probe/probe.py" predict "$probe_replay_dir"
TriShardBench/.venv/bin/python -B "$probe/probe.py" score "$probe_replay_dir"
diff -u <(jq -S '.predictions' "$probe/run/predictions.json") <(jq -S '.predictions' "$probe_replay_dir/predictions.json")
diff -u <(jq -S 'del(.predictions_sha256)' "$probe/run/results.json") <(jq -S 'del(.predictions_sha256)' "$probe_replay_dir/results.json")
```

The replay reproduced all 288 row predictions and logits and every scored summary exactly. [`run/predictions.json`](run/predictions.json) stores the per-row logits, choice and clock timings. [`run/results.json`](run/results.json) stores cell counts, paired transitions, category summaries, and file hashes.
