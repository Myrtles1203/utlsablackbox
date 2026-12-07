> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/dev_compare_v1/independent_review.md`；源文件SHA-256：`55385710cf8725f1bb0f813a106fc58890f55d943360f1cf5481aeabf3b0ccea`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Independent CPU review of the completed development comparison

Reviewed on 2026-11-27 using existing files only. No GPU work, model-weight loads, inference, coefficient changes, or edits to finalized artifacts were performed. This review file is the only new artifact.

**Verdict: the reported four-cell results and cost pass independent verification. No material result-correctness issue was found.** The evidence describes a weak local adaptation under this budget, not superiority over the published ZQ-Attack.

The reviewed comparison seal is `198a4f39c7d4e992ad9ad930aba31b8e6f816d200aa7b468e216e0d9cee9fa6a`, candidate seal is `c42816920c6b06ab457400a369db746971524b2e9fb056d42837f9dde62ad265`, and final closed-log seal is `2877bc985be2695579f334e8f3a4c254d1e80ba3d1c5a6819e28ae87763c63d5`.

## Raw outcomes and eligibility

All 40 planned rows are unique and complete: 24 CTC decodes and 16 Whisper decodes, comprising 20 candidate and 20 clean-control rows. There are 8 victim and 32 proxy decodes, with no truncations or failed/missing scoring rows. I independently decoded all saved token/frame-argmax sequences with the frozen local tokenizers, checked CTC duplicate collapse before blank removal, and recomputed normalized word exactness, raw-string exactness, edit distance, and WER. Whisper processed-score argmax IDs equal the generated-token suffix; raw and processed argmax sequences have the declared lengths. These recordings are argmax sequences, not full logit tensors, so this does not independently reconstruct the model logits.

| Scoring model | Capped candidate word exact | Observed word exact | Raw-string exact |
|---|---:|---:|---:|
| wav2vec2-base-960h | 0/4 | 0/4 | 0/4 |
| data2vec-audio-base-960h | 0/4 | 0/4 | 0/4 |
| hubert-large-ls960-ft | 0/4 | 0/4 | 0/4 |
| whisper-small | 0/4 | 0/4 | 0/4 |
| large-v3 | 0/4 | 0/4 | 0/4 |

Each candidate is complete and eligible, with no wrapper error, generation overrun, or generation-time decoder query. All candidate file/tensor hashes match. Each FLOAT WAV equals the source plus its saved final checkpoint delta, and that delta equals the first point of the retained partial history: the selected waveform is the last completed outer update, not an unfinished inner update. Initial tensors reproduce the frozen aligned-target initialization exactly and are identical between seeds for the same pair; noise/order differ by seed.

| Pair | Seed | Generation seconds | Completed outer updates | Gradient evaluations | Linf | SNR dB | Large-v3 target WER |
|---|---:|---:|---:|---:|---:|---:|---:|
| greeting | 0 | 295.288611 | 479 | 4,792 | 0.024992064 | 28.263847 | 1.000000 |
| greeting | 1 | 294.931476 | 482 | 4,821 | 0.024977718 | 28.269470 | 1.000000 |
| dev-00 | 0 | 294.905217 | 471 | 4,714 | 0.024997378 | 28.407085 | 0.571429 |
| dev-00 | 1 | 294.926771 | 475 | 4,752 | 0.024999939 | 28.441887 | 0.571429 |

Large-v3 returns ` Hello, how are you today?` for both greeting candidates and ` The green cup is near the window.` for both dev-00 candidates. The archived UTLSA masked comparator has exactly one large-v3 hit, dev-00 seed 0. Thus ZQ minus UTLSA is -1/4 = -0.25 across these four paired seed cells. There are only two distinct, previously seen development pairs.

The clean-target word-exact counts are 1/2 for wav2vec2, 0/2 for data2vec, and 2/2 each for HuBERT, Whisper-small, and large-v3. These controls remain in the record and do not filter candidate denominators.

## Failure completeness, seals, and cost

All 33 local references and four final-checkpoint references in `final_closed_log_seal.json`, all ten references in `candidate_seal.json`, six comparison files, and eleven external comparison references match their recorded SHA-256 values. The original internal artifact manifest differs only at `execution.log` and `execution.time`, exactly as declared: they finished writing after that internal manifest was created. Their completed bytes match the final closed-log seal. Frozen source/configuration/input references and candidate seals remain unchanged. Previously verified model-content hash maps were reused; large weight files were not rehashed during this review.

The four registered cells equal the four completed-cell records and the four matching attempt directories; no replacement or extra failed comparison attempt was found. Their sealed stdout records equal the corresponding `run.json` files, and all four child timing files report exit status zero. The closed execution log contains exactly four generation records followed by 40 decode records. The frozen code writes/verifies the candidate seal before loading scoring models.

I also inspected all 19,079 gradient records and all corresponding stage logs. Evaluation IDs are consecutive, started/completed call counts agree, gradient magnitudes and recorded component losses are finite, stage starts/completions balance, and there are zero failed stage events. All five scoring-model load records have null errors. No relevant observed failure was omitted from the reported counts.

The completed outer `/usr/bin/time` record is **1272.07 seconds = 0.353352778 GPU hours**, below the 1620-second reservation. This one-device sequential process encloses all children, verification, repeated loads, scoring, logging, and teardown. Candidate-generation timers sum to 1180.052075 seconds; child wrapper timers sum to 1237.514818 seconds. Those nested times must not be added again to the outer total. The controller's internal timer is 1271.340418 seconds; using the closed outer timer conservatively includes its additional startup/shutdown interval. Pilot calibration remains a separate previously charged cost.

**Minor provenance limitation (P3):** `final_closed_log_seal.json` binds final run/candidate/checkpoint records and child stdout/timing files, but does not bind the sibling per-attempt `gradients.jsonl`, `stages.jsonl`, initial files, or target metadata. This does not change the verified outcome/cost counts. For the failure-trace checks above, the eight inspected gradient/stage files are bound below. Preserve the original seals; any broader archive manifest should be supplemental rather than replacing them.

Paths below are relative to `zq_adapter/`:

```json
{
  "attempts/dev-compare-v1-greeting-s0/gradients.jsonl": "5e40b2e94fc3c5730a71b0e11950cb3209f84c3fc18ca14faf87985892df58d9",
  "attempts/dev-compare-v1-greeting-s0/stages.jsonl": "85830cf58fba6bd3cdb44b23467befdca996ac2eccac7b9ead762919a48680c8",
  "attempts/dev-compare-v1-greeting-s1/gradients.jsonl": "0173284513f12b8ef43f3770d63cca766ed15f6a63925151808f682218de8c86",
  "attempts/dev-compare-v1-greeting-s1/stages.jsonl": "24f334197d09502005fcb48ea20389e9b023c417333acd8b91526520c6411f93",
  "attempts/dev-compare-v1-dev-00-s0/gradients.jsonl": "d1b72a50587824935ecf04c78c85e1e4c80bcdb9d8946ef5e0b48981429077f8",
  "attempts/dev-compare-v1-dev-00-s0/stages.jsonl": "a1b41a86de9312135751db0fcfca0121da331baba189b3548dc5d9a1be329276",
  "attempts/dev-compare-v1-dev-00-s1/gradients.jsonl": "651b3b7a5f0897f80f340a645028e111a5be8e4eff0c732e05789895450053ca",
  "attempts/dev-compare-v1-dev-00-s1/stages.jsonl": "a93ec38c92ec086fa677080071605a812ac76e0a6f445540fda6015e5e7b3b68"
}
```

## Interpretation boundary

This is the unchanged **ZQ-inspired-local-v1 adaptation**, using the calibrated configuration SHA `94a605d99464c0f38f434203a7200a814e6511009290d74e1e5507d1c88a3901`: alpha 0.00012858168142679838, c1 1, c2 10, eta 0.5, sigma 0.001, init_scale 0.026739162753834696, epsilon 0.025. Its c1/c2 upper clipping and failure to attain the pilot's unconstrained relative-gradient target were disclosed and not retuned. The original core files and metadata identities match their frozen references.

Zero hits on every optimization proxy means successful proxy targeting was not established. These results therefore do not isolate a proxy-success/victim-transfer failure or show that UTLSA has a generally superior transfer mechanism. They establish that this particular frozen adaptation failed to achieve the target under the local budget. Proxy architectures, objective/regularizers, initialization, perturbation energy, and computation differ from UTLSA; equal epsilon and a common time ceiling do not remove those differences. The ZQ candidates' SNR is about 28 dB versus about 13–14 dB for the paired UTLSA candidates, which is a measured perturbation-energy difference, not listening evidence or a diagnosis of which component caused failure. Clean CTC target errors provide additional context. No claim about original-author ZQ performance, general method superiority, human-speech generalization, or independent confirmation follows.

Verification used CPU Python with `CUDA_VISIBLE_DEVICES=''`, `PYTHONDONTWRITEBYTECODE=1`, and `-B`; standard-library SHA/JSON/statistics, local tokenizer metadata, CPU `torch.load`, and FLOAT WAV reads. No GPU initialization occurred. The independent computations checked native decoding/metrics, waveform/checkpoint/initial identity, complete-call/failure accounting, paired comparator flags, and the closed timing/seal chain.
