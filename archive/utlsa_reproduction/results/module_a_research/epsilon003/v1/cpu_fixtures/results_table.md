> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/epsilon003/v1/cpu_fixtures/results_table.md`；源文件SHA-256：`4274ab97b52efc205af9800c1eab657fb4962df8932d7312692cebe71f7b12cb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Paired epsilon .03 masked-only development results

Paired epsilon .03 versus prior .025 masked-only development comparison with identical unscaled .025-uniform saved starts. Two previously seen pairs/two seeds; no superiority or confirmation claim. Report perturbation/SNR tradeoff.

| pair | seed | arm | status | steps | seconds | Linf | SNR dB | base primary | small primary | medium primary | large-v3 primary | large-v3 observed | large-v3 WER | large-v3 text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dev-00 | 0 | masked_encoder | failed | 100 | 299.000 | 0.03000000 | 12.00 | 0 | 0 | 0 | 0 | None | missing | fixture injected failure |
| dev-00 | 1 | masked_encoder | missing | 100 | 299.000 | 0.03000000 | 12.00 | 0 | 0 | 0 | 0 | None | missing | fixture missing |
| greeting | 0 | masked_encoder | complete | 100 | 299.000 | 0.03000000 | 12.00 | 1 | 1 | 1 | 1 | True | 0.000 | Open the door behind you. |
| greeting | 1 | masked_encoder | complete | 100 | 300.010 | 0.03000000 | 12.00 | 0 | 0 | 0 | 0 | True | 0.000 | Open the door behind you. |

Conservative GPU-associated cost: 0.000 seconds = 0.000000 GPU hours.
Final scoring: 2 held-out-model queries and 6 proxy queries; zero during generation.
All 4 registered cells and available final candidates were sealed before any new held-out-model output.
Primary counts retain denominator 4 per arm/model; failed, missing or over-budget cells count as failures. Observed matches are separate sensitivity results.

See summary.json for clean controls, raw exact matches, per-proxy losses, initial tensor identities and phase costs.
