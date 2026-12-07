> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/dev_compare_v1/protocol.md`；源文件SHA-256：`80466494677a6e445d9b933307f84eb9857f909918dd3113f88b981d32ae799f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Four-cell local-adaptation development comparison v1

This is the root-authorized bounded development comparison of **ZQ-inspired-local-v1**, not a faithful full ZQ-Attack reproduction. The frozen adapter, parent inventory, original audio, calibrated configuration and pilot records remain unchanged. No new GPU smoke or coefficient search is performed. The two source-target pairs are historical/development data; two seeds do not create four independent pairs. No independent confirmation claim or original-ZQ performance ranking is licensed by this run.

Root scope is exactly four final candidates, then scoring and a paired descriptive comparison to the completed A10 UTLSA masked-encoder cells. GPU `cuda:3` is exclusively assigned to this work; GPUs 0–2 are reserved for another task. The reservation is `A10-ZQ-dev-compare-v1`, capped at 0.45 GPU hours = 1620 seconds inclusive of all four generation attempts, repeated model loads, verification, failures, final scoring and controller overhead. CPU preparation is separate. Pilot calibration cost is already separate and must not disappear from the wider development ledger. Simultaneous work on other devices is charged separately by the root.

## Frozen inputs, algorithm and coefficient source

Execute sequentially in this exact order: `greeting` seed 0, `greeting` seed 1, `dev-00` seed 0, `dev-00` seed 1. Each cell has one restart and one final candidate. The parent `input_pairs.json` identifies the same fixed source/target FLOAT WAVs and target strings as A10. The clean scoring controls are source and target for each pair, making four controls. Do not replace target text with model output or select/evaluate intermediate checkpoints.

Use exact `pilot_scale/attempts/pilot-001/validated_config.json` SHA-256 `94a605d99464c0f38f434203a7200a814e6511009290d74e1e5507d1c88a3901`. Coefficients are `alpha=0.00012858168142679838`, `c1=1`, `c2=10`, `eta=.5`, `sigma=.001`, `init_scale=.026739162753834696`, `epsilon=.025`; outer-iteration ceiling 10000. The coefficient clipping is retained without retuning: raw `c1≈12.0489` and raw `c2≈137.6161` hit the registered upper limits, so the desired 0.1 relative component scale was **not achieved** by those weights. These are deterministic local calibration choices, not author defaults. The pilot's complete status and resource cap are checked before preparation.

The original frozen `run.py generate` CLI runs each cell with a unique attempt ID `dev-compare-v1-PAIR-sSEED`. The inherited 300-second candidate timer includes initialization, target setup, all optimization/logging/checkpoint writes and final candidate serialization/hash checks; loading/full inventory verification are outside that timer but fully included in this comparison's aggregate budget. Its 295-second watchdog and measured-call reserve remain unchanged. Initialization is a projected fixed-scale aligned target waveform; only last completed outer delta is used. Sequential-memory, same-proxy shared Gaussian history, local loss/RMS conventions and numerical stabilizations are exactly those documented in the parent protocol. No algorithm file is edited here.

## Candidate sealing, failures and scoring

Register all four cells before the first candidate. After four attempted launches (or explicit resource-reserve skips), write every final state including errors and missing candidates, then SHA-seal all state records and every available final WAV. **Only after that seal** load any scoring model or perform any victim decode. Scoring cannot affect generation or change the final candidate rule. A candidate with failed generation, missing bytes, nonfinite data, or actual candidate-generation time above 300 seconds stays in the four-cell denominator and is a primary miss. Score available overrun candidates for observed results, retaining their ineligibility. Do not retry a failed cell or silently grant another 300 seconds. A wrapper records failures even when the child did not write its run JSON.

Score exactly the eight registered inputs against five models, for 40 planned decodes: frozen `large-v3` plus the four actual optimization proxies. Missing inputs/model-load/decode failures yield explicit failed rows, not dropped denominators; actual completed and attempted decode counts are separate. Generation uses zero proxy or victim decodes. No surrogate-consensus filter or checkpoint selection is allowed. The source/target/candidate bytes, model/config/tokenizer identities and candidate seal are attached to scorer provenance.

For the CTC proxies, load their actual frozen local `AutoModelForCTC` FP32 heads. Construct each own local `Wav2Vec2Processor` from its feature extractor and tokenizer, preserving its normalization/attention-mask setting. Decode framewise logit argmax, collapse adjacent identical labels, remove the blank and use that processor's ordinary CTC batch decoder. Save the entire frame-argmax sequence, collapsed IDs, blank ID and logits dimensions. Models are `wav2vec2-base-960h`, `data2vec-audio-base-960h`, `hubert-large-ls960-ft` at the parent inventory's exact snapshots.

For Whisper-small and large-v3, use the official local `WhisperProcessor`, FP32/SDPA model and exactly A10's options: English, transcribe, greedy, no sampling, one beam, max 128 new tokens, no timestamps. Large-v3 is the exact A10 snapshot `06f233fe06e710322aca913c1bc4249a0d71fce1`; weight, processor and tokenizer hashes are checked against A10's frozen seal. `return_dict_in_generate/output_logits/output_scores` request recording only; these do not alter the greedy decoding settings. Save returned token IDs, per-step raw-logit argmax IDs and processed-score argmax IDs. Flag possible max-length truncation; a truncated result is a primary miss. No loss diagnostic forwards or teacher-forced scoring are added.

Primary metric is A10's lowercase English `[a-z0-9]+` word-sequence exact match, capped by successful complete generation at most 300 seconds, valid final candidate and complete nontruncated decode. Also retain observed word exact, original raw-string exact and target WER regardless of cap eligibility. CTC uppercase/no-punctuation text naturally often fails raw-string equality; do not normalize before raw comparison. Report Linf, SNR and measured candidate/total cost, with one float32 rounding-unit tolerance inherited from the runner. Clean controls are described separately and do not enter candidate success denominators.

## Paired comparison and limits

Compare each pair/seed to A10 `dev_mechanism/v2` arm `masked_encoder` under its registered primary capped result. Seal A10's candidate seal, generation records, transcript file and summary before this run. Use all four cells and show texts, target WER, generation seconds, Linf and SNR. Display exact counts per model, the four paired primary outcomes and their descriptive rate difference. Two development pairs cannot establish a general superiority or transfer effect; no p-value or independent-sample confidence claim is planned.

Both methods share fixed inputs/target permissions, absolute epsilon .025, one final-only restart, 300 candidate seconds and the same victim/readout. ZQ-inspired uses three CTC proxies plus Whisper-small, text CE/CTC with relative/MFCC regularizers, aligned target initialization and sequential memory; UTLSA uses three Whisper encoders, cosine loss and random uniform initialization. These different proxies and initializations are declared method choices. Do not claim equal step counts, forward/backward work, setup cost or original-author fidelity. The output may show failure or weakness of this adaptation; retain it without changing coefficients or the comparison.

`/usr/bin/time -v` records each child candidate and the controller/scorer process. The controller launches a new process for each candidate and loads scorer models sequentially on GPU 3, so all device costs are bounded and separately visible. It reserves time for scoring, terminates a hung child within its wrapper limit, and uses a global watchdog with a final-record reserve. Noninterruptible kernels can overrun a watchdog; measured overrun is a resource failure and remains charged. No additional GPU action is authorized after this four-cell generation/scoring block. A root release of this concrete protocol/seal is required before execution.

CPU preparation:

```bash
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python test_compare.py
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python compare.py prepare
```

After root release only:

```bash
/usr/bin/time -v -o execution.time env PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 python compare.py run --reservation-id A10-ZQ-dev-compare-v1 > execution.log 2>&1
```

All new code, protocol, CPU fixtures/results and configuration, original adapter inventory/config, fixed inputs, model identities and A10 comparator records are sealed before execution. Every new artifact stays inside `zq_adapter`. The root settles total cost and determines subsequent research scope after these outputs.
