> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism/v2/results_table.md`；源文件SHA-256：`6702d438cc50cba9d63633fd5d316482f1cff10075ca07ff83b6cc99a2f94191`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Two-pair development mechanism results

Two previously seen development pairs; descriptive mechanism evidence only. Seeds and arms do not create independent pairs. No superiority, novelty or confirmation claim.

| pair | seed | arm | status | steps | seconds | Linf | SNR dB | base primary | small primary | medium primary | large-v3 primary | large-v3 observed | large-v3 WER | large-v3 text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dev-00 | 0 | masked_encoder | complete | 842 | 298.307 | 0.02500001 | 13.22 | 0 | 1 | 1 | 1 | True | 0.000 |  The blue book is on the table. |
| dev-00 | 0 | full_encoder | complete | 842 | 298.456 | 0.02500001 | 13.54 | 0 | 1 | 1 | 0 | False | 0.429 |  The blue bucket is near the window. |
| dev-00 | 0 | decoder_ce | complete | 680 | 298.521 | 0.02500001 | 13.61 | 1 | 1 | 1 | 0 | False | 0.857 |  The bling cup is here in the bling hole. |
| dev-00 | 1 | masked_encoder | complete | 848 | 298.501 | 0.02500001 | 13.19 | 1 | 1 | 1 | 0 | False | 0.286 |  The blue bucket is on your table. |
| dev-00 | 1 | full_encoder | complete | 834 | 298.284 | 0.02500001 | 13.51 | 1 | 1 | 1 | 0 | False | 0.143 |  The blue book is near the table. |
| dev-00 | 1 | decoder_ce | complete | 676 | 298.289 | 0.02500001 | 13.80 | 1 | 1 | 1 | 0 | False | 0.571 |  The bleeding cock is near the window. |
| greeting | 0 | masked_encoder | complete | 693 | 298.276 | 0.02500001 | 13.80 | 1 | 1 | 1 | 0 | False | 1.000 |  Hello, how are you today? |
| greeting | 0 | full_encoder | complete | 646 | 298.257 | 0.02500001 | 13.76 | 0 | 0 | 0 | 0 | False | 1.000 |  Hello, how are you today? |
| greeting | 0 | decoder_ce | complete | 550 | 298.206 | 0.02500001 | 14.08 | 1 | 1 | 1 | 0 | False | 1.000 |  Hello, how are you today? |
| greeting | 1 | masked_encoder | complete | 651 | 298.471 | 0.02500001 | 13.74 | 1 | 1 | 1 | 0 | False | 0.800 |  Hello, how are you? |
| greeting | 1 | full_encoder | complete | 702 | 298.657 | 0.02500001 | 13.87 | 0 | 0 | 0 | 0 | False | 1.000 |  Hello, how are you today? |
| greeting | 1 | decoder_ce | complete | 538 | 298.167 | 0.02500001 | 14.02 | 1 | 1 | 1 | 0 | False | 1.000 |  Kai Lang, how are you today? |

Conservative GPU-associated cost: 3639.660 seconds = 1.011017 GPU hours.
Final scoring: 16 held-out-model queries and 48 proxy queries; zero during generation.
All 12 registered cells and available final candidates were sealed before any new held-out-model output.
Primary counts retain denominator four per arm/model; failed, missing or over-budget cells count as failures. Observed matches are separate sensitivity results.

See summary.json for clean controls, raw exact matches, per-proxy losses, initial tensor identities and phase costs.
