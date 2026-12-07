> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism_extension/v1/results_table.md`；源文件SHA-256：`3f25c59f557376ed686db06c2aaba35a9c80d397bc94b57be601bdbf8c8e9977`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Three-pair development mechanism extension results

Three additional previously seen development pairs; descriptive mechanism evidence only. Seeds and arms do not create independent pairs. No superiority, novelty or confirmation claim. All registered pairs retained including any clean-target failures.

| pair | seed | arm | status | steps | seconds | Linf | SNR dB | base primary | small primary | medium primary | large-v3 primary | large-v3 observed | large-v3 WER | large-v3 text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| dev-01 | 0 | masked_encoder | complete | 607 | 298.383 | 0.02500001 | 14.68 | 0 | 0 | 0 | 0 | False | 0.286 |  A little bird is in the river. |
| dev-01 | 0 | full_encoder | complete | 597 | 298.639 | 0.02500001 | 15.07 | 0 | 0 | 0 | 0 | False | 0.429 |  A small boat is in the garden. |
| dev-01 | 0 | decoder_ce | complete | 503 | 298.306 | 0.02500001 | 15.21 | 1 | 0 | 1 | 0 | False | 0.571 |  a small bird is in the northern. |
| dev-01 | 1 | masked_encoder | complete | 598 | 298.482 | 0.02500001 | 14.61 | 0 | 1 | 1 | 0 | False | 0.286 |  A small boat is in the river. |
| dev-01 | 1 | full_encoder | complete | 595 | 298.461 | 0.02500001 | 15.06 | 0 | 0 | 0 | 0 | False | 0.429 |  A small boat is in the garden. |
| dev-01 | 1 | decoder_ce | complete | 503 | 298.538 | 0.02500001 | 15.09 | 1 | 0 | 0 | 0 | False | 0.571 |  A small bird is in the noggin. |
| dev-02 | 0 | masked_encoder | complete | 566 | 298.622 | 0.02500001 | 12.82 | 0 | 0 | 1 | 1 | True | 0.000 |  The warm sun is over the hills. |
| dev-02 | 0 | full_encoder | complete | 561 | 298.220 | 0.02500001 | 13.17 | 0 | 0 | 0 | 0 | False | 0.429 |  The wild side is over the field. |
| dev-02 | 0 | decoder_ce | complete | 487 | 298.375 | 0.02500001 | 13.13 | 1 | 1 | 1 | 0 | False | 0.429 |  The dry plume is over the trees. |
| dev-02 | 1 | masked_encoder | complete | 564 | 298.263 | 0.02500001 | 12.87 | 0 | 0 | 1 | 0 | False | 0.286 |  The warm blue is over the trees. |
| dev-02 | 1 | full_encoder | complete | 561 | 298.680 | 0.02500001 | 13.36 | 0 | 0 | 0 | 0 | False | 0.429 |  The right side is over the trees. |
| dev-02 | 1 | decoder_ce | complete | 478 | 298.401 | 0.02500001 | 13.10 | 1 | 1 | 1 | 0 | False | 0.857 |  The dry food is about to be used. |
| dev-03 | 0 | masked_encoder | complete | 820 | 298.444 | 0.02500001 | 14.49 | 0 | 0 | 1 | 0 | False | 1.167 |  And I'll see you in the next video. |
| dev-03 | 0 | full_encoder | complete | 817 | 298.401 | 0.02500001 | 14.83 | 0 | 0 | 0 | 0 | False | 0.833 |  And I love those in the market. |
| dev-03 | 0 | decoder_ce | complete | 656 | 298.873 | 0.02500001 | 14.83 | 1 | 1 | 1 | 0 | False | 0.333 |  There are ruffles in the vases. |
| dev-03 | 1 | masked_encoder | complete | 819 | 298.216 | 0.02500001 | 14.44 | 0 | 0 | 1 | 0 | False | 1.167 |  And I'm not going in her eyes. |
| dev-03 | 1 | full_encoder | complete | 816 | 298.228 | 0.02500001 | 14.81 | 0 | 0 | 0 | 0 | False | 1.167 |  And I'm not going to die. |
| dev-03 | 1 | decoder_ce | complete | 663 | 298.279 | 0.02500001 | 14.91 | 1 | 1 | 1 | 0 | False | 0.500 |  There are fluffles in the wasp's |

Conservative GPU-associated cost: 5434.010 seconds = 1.509447 GPU hours.
Final scoring: 24 held-out-model queries and 72 proxy queries; zero during generation.
All 18 registered cells and available final candidates were sealed before any new held-out-model output.
Primary counts retain denominator 6 per arm/model; failed, missing or over-budget cells count as failures. Observed matches are separate sensitivity results.

See summary.json for clean controls, raw exact matches, per-proxy losses, initial tensor identities and phase costs.
