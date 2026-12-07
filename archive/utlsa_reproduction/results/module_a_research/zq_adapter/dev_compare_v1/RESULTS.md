> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/dev_compare_v1/RESULTS.md`；源文件SHA-256：`9c7da0d22782acb053a8f5dfdfed669f32617e7b04866498878c179e5c8b11df`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Completed local development comparison

All four registered candidates completed within 300 seconds each, and all 40 planned decodes completed after the candidate seal. ZQ-inspired-local-v1 reached 0/4 target sentences on each of its four proxies and on large-v3. The frozen UTLSA masked-encoder comparator reached 1/4 on large-v3. These four paired cells represent only two development source-target pairs.

Large-v3 preserved the original source transcript for every ZQ candidate. This is a failure to achieve the target already on the optimization proxies, rather than a demonstrated proxy-success/victim-transfer gap. The local coefficients and proxy set do not reproduce the published ZQ-Attack; clipped c1/c2 weights did not meet the pilot's unconstrained relative-gradient scale target and were retained without tuning.

Measured total process wall time was 1272.07 seconds (0.353353 conservative GPU hours), below the 1620-second reservation. Candidate generation summed to 1180.052 seconds, with 19079 proxy forward/backward pairs; scoring added 8 victim and 32 proxy decodes. Repeated loads, verification, logging and failed-call costs (none) remain in total time. Calibration cost is separate.

See comparison_table.md for paired results, summary.json for metrics, scoring/transcripts.jsonl for all texts/token and argmax sequences, final_validation.json for cost and checkpoint checks, and final_closed_log_seal.json for completed output hashes. The original internal artifact seal included two active logs; only execution.log and execution.time changed at process exit, as recorded by final validation. No frozen code, candidate or input seal was replaced.

GPU 3 was released after process exit. No additional GPU work or coefficient changes were performed here.
