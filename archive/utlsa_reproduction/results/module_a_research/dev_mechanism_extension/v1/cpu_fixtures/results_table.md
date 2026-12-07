> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism_extension/v1/cpu_fixtures/results_table.md`；源文件SHA-256：`353a8bbef3b653108cd33a8666ed2bd4ad19d287476e20948daaf99b03205c77`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Three-pair development mechanism extension results

Three additional previously seen development pairs; descriptive mechanism evidence only. Seeds and arms do not create independent pairs. No superiority, novelty or confirmation claim. All registered pairs retained including any clean-target failures.

| pair | seed | arm | status | steps | seconds | Linf | SNR dB | base primary | small primary | medium primary | large-v3 primary | large-v3 observed | large-v3 WER | large-v3 text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dev-01 | 0 | masked_encoder | complete | 100 | 298.500 | 0.02500000 | 10.00 | 1 | 1 | 1 | 1 | True | 0.000 | target |
| dev-01 | 0 | full_encoder | failed | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | CPU fixture injected failure |
| dev-01 | 0 | decoder_ce | missing | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | CPU fixture missing cell |
| dev-01 | 1 | masked_encoder | complete | 100 | 300.010 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | True | 0.000 | target |
| dev-01 | 1 | full_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-01 | 1 | decoder_ce | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-02 | 0 | masked_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-02 | 0 | full_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-02 | 0 | decoder_ce | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-02 | 1 | masked_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-02 | 1 | full_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-02 | 1 | decoder_ce | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-03 | 0 | masked_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-03 | 0 | full_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-03 | 0 | decoder_ce | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-03 | 1 | masked_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-03 | 1 | full_encoder | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |
| dev-03 | 1 | decoder_ce | complete | 100 | 299.000 | 0.02500000 | 10.00 | 0 | 0 | 0 | 0 | None | missing | score missing |

Conservative GPU-associated cost: 100.000 seconds = 0.027778 GPU hours.
Final scoring: 2 held-out-model queries and 6 proxy queries; zero during generation.
All 18 registered cells and available final candidates were sealed before any new held-out-model output.
Primary counts retain denominator 6 per arm/model; failed, missing or over-budget cells count as failures. Observed matches are separate sensitivity results.

See summary.json for clean controls, raw exact matches, per-proxy losses, initial tensor identities and phase costs.
