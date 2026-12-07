> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_runner_draft/operational_smoke_v1/README.md`；源文件SHA-256：`8cfde453507c07b1f464df3cabae0a27dced8d3fe586db6c9a52ab0410258c0e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Known-development operational smoke v1

Completed the root-released, original `dev-00` operational preflight on GPU 0 after extension generation/scoring released the device. This is development diagnostics only; no confirmation input or sample draw was used.

Both generated candidates were eligible: masked Whisper completed 612 updates in 298.373 seconds; the calibrated ZQ local adaptation completed 450 outer iterations and 4501 gradient evaluations in 295.088 seconds. The complete statuses and both WAVs were sealed before any decode. All 23/23 requests completed (14 clean controls on six local proxies plus large-v3, and 9 candidate requests on each method's actual proxy set plus large-v3). Both workers exited 0 with no missing rows or loading/query failures.

Charged total: **666.281266 seconds = 0.185078 GPU hours**, comprising 621.386614 seconds generation/loading/switching and 44.894653 seconds scoring/loading. Cap: 900 seconds; no retry or new allocation was used. Full timing, CPU/RSS, raw text/tokens, Linf/SNR and local processor records remain in the run directory.

On large-v3 the clean source and target were correctly recognized. The masked candidate produced “The blue bucket on the table.” and ZQ produced the original source sentence; neither matched the target word sequence. These outcomes were not used to choose parameters or methods. `run/development_outcomes.json` is deliberately labeled development-only and is rejected by the formal confirmation analyzer.

Original parent code, coefficients, input WAVs and models retain their sealed hashes. The wrapper successfully exercised the unchanged generation functions, derived new-pair ZQ metadata, output routing, 300-second clocks, atomic checkpoints, candidate/status gating, all seven scoring model branches and total-cost accounting. No code fixes were needed during this real attempt. GPU 0 is released; no further smoke work is planned.

See `operational_summary.json`, `run/scoring_results.json`, `run/generation_states.json`, `run/costs.jsonl` and the candidate/outcome seals for the exact evidence. Passing this preflight does not freeze or release a confirmation experiment.
