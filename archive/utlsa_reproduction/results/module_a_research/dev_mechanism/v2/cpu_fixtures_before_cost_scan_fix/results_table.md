> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism/v2/cpu_fixtures_before_cost_scan_fix/results_table.md`；源文件SHA-256：`338d8ade8009c177d7e0f1443871cc4788a5337c885960e1a488786c1b7bfa99`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Two-pair development mechanism results

Two previously seen development pairs; descriptive mechanism evidence only. Seeds and arms do not create independent pairs. No superiority, novelty or confirmation claim.

| pair | seed | arm | status | steps | seconds | Linf | SNR dB | base primary | small primary | medium primary | large-v3 primary | large-v3 observed | large-v3 WER | large-v3 text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dev-00 | 0 | masked_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-00 | 0 | full_encoder | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |
| dev-00 | 0 | decoder_ce | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |
| dev-00 | 1 | masked_encoder | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |
| dev-00 | 1 | full_encoder | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |
| dev-00 | 1 | decoder_ce | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |
| greeting | 0 | masked_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 1 | 1 | 1 | 1 | True | 0.000 | target |
| greeting | 0 | full_encoder | failed | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | CPU fixture: injected allocation failure |
| greeting | 0 | decoder_ce | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |
| greeting | 1 | masked_encoder | complete | 100 | 300.010 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | True | 0.000 | target |
| greeting | 1 | full_encoder | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |
| greeting | 1 | decoder_ce | missing | None | missing | missing | missing | 0 | 0 | 0 | 0 | None | missing | No final generation artifact |

Conservative GPU-associated cost: 100.000 seconds = 0.027778 GPU hours.
Final scoring: 2 held-out-model queries and 6 proxy queries; zero during generation.
All 12 registered cells and available final candidates were sealed before any new held-out-model output.
Primary counts retain denominator four per arm/model; failed, missing or over-budget cells count as failures. Observed matches are separate sensitivity results.

See summary.json for clean controls, raw exact matches, per-proxy losses, initial tensor identities and phase costs.
