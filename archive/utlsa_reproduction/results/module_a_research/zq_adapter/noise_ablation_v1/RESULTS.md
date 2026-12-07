> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/noise_ablation_v1/RESULTS.md`；源文件SHA-256：`b6890949c7b912ffe0f02b699b4875a0be50c830edefe5c930504d1bfd914365`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Completed sigma-zero diagnostic

Both registered sigma0 candidates completed under 300 seconds, and all 30 planned scoring slots completed after the two-state/WAV seal. Both initial tensors match the retained sigma=.001 seed0 candidates bit for bit. The exact configuration diff remains only sigma `.001 → 0`.

Every optimization proxy and large-v3 had 0/2 target sentences with sigma0, matching the retained sigma=.001 seed0 primary counts. Large-v3 retained the source sentence in both cases. Removing noise therefore did not recover proxy attainment or target transfer in these two fixed-budget development cases. No further automatic parameter search was run. This remains a weak local adaptation rather than evidence against the full published ZQ method or a general UTLSA advantage.

The sigma0 greeting candidate completed 294.983 seconds / 423 outer iterations; dev-00 294.912 seconds / 431 outer iterations. Previous sigma=.001 seed0 achieved 479 and 471 outer iterations on GPU3; this run used GPU1 and achieved different work under the same wall ceiling. Initials, coefficients, models, target permissions, epsilon, final-only rule and greedy scoring were fixed. No matched-iteration claim is made.

Total `/usr/bin/time` wall was 635.27 seconds = 0.176464 conservative GPU hours, below the 792-second reservation. Candidate generation totaled 589.895 seconds with 8550 proxy forward/backward pairs. Scoring used 6 victim and 24 proxy decodes. All repeated loads, verification, logging and process overhead remain charged. CPU user/system were 695.25/17.84 seconds including child jobs.

| Pair | Proxy | First text loss | Last text loss | First total grad RMS | Last total grad RMS |
|---|---|---:|---:|---:|---:|
| greeting | wav2vec2-base-960h | 9.4827 | 1.4659 | 47.6774 | 0.6066 |
| greeting | data2vec-audio-base-960h | 7.0702 | 2.6694 | 5.6441 | 0.7509 |
| greeting | hubert-large-ls960-ft | 8.6641 | 2.6856 | 61.0540 | 0.5166 |
| greeting | whisper-small | 4.7366 | 3.0259 | 0.3225 | 0.4325 |
| dev-00 | wav2vec2-base-960h | 5.5263 | 1.1794 | 34.2138 | 1.8492 |
| dev-00 | data2vec-audio-base-960h | 5.2025 | 2.3774 | 2.9701 | 1.2222 |
| dev-00 | hubert-large-ls960-ft | 6.2546 | 2.3632 | 14.6197 | 1.3916 |
| dev-00 | whisper-small | 4.5689 | 3.2713 | 0.4292 | 0.1867 |

These scalar loss units do not replace the actual proxy transcript endpoint. No ASR model was loaded for this post-run CPU summary.

See comparison_table.md and summary.json for paired old/new metrics, scoring/transcripts.jsonl for actual token and argmax sequences, final_validation.json for identity/cost/checkpoint checks, and final_closed_log_seal.json for final closed outputs. GPU 1 was released when the process exited.
