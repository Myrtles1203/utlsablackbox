> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/development_cost_profile/README.md`；源文件SHA-256：`558fe6000387a972fb3fd3607399fbbb349fbd65ab4c738ef16d1eb5c80b8574`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A10/A11 development cost profile

Completed five-pair, two-seed development experiment. This is a description of existing records, with no new candidates or model calls.

|Objective|Pairs / seed cells|Large-v3 hits|Updates min / median / max|Median mean-update seconds|Generation seconds, nested total|
|---|---:|---:|---:|---:|---:|
|masked_encoder|5 / 10|2/10|564 / 672.0 / 848|0.4435|2983.965|
|full_encoder|5 / 10|0/10|561 / 674.0 / 842|0.4427|2984.281|
|decoder_ce|5 / 10|0/10|478 / 544.0 / 680|0.5469|2983.955|

Within each pair/seed, all three arms used the same GPU index and initial tensor. The median masked/CE completed-update ratio was 1.223. The frozen encoder-only objective avoids decoder work, but GPU indices do not prove identical thermal, power or host-load conditions. Full per-cell ratios are in summary.json.

Every arm has a 300-second generation cap. These counts therefore show different update throughput under that cap, rather than lower total generation expenditure. Encoder and decoder forwards/backwards are separately listed in the JSON; counts do not equate operations across model sizes.

These nested generation totals omit shared loading, final decoding, smoke attempts and failures. They must not be added to the canonical process-cost ledger. Full charged costs remain in budget.json. Five independent pairs, repeated seeds and three proxy readouts cannot be treated as 10 or 30 independent pairs.

The observed masked 2/10 versus CE 0/10 development difference does not establish a cost advantage at matched success, stable transfer, or an external-method superiority. A15 separately diagnoses matched update endpoints and repeats on one GPU.

Recompute in a fresh copy/output directory: `CUDA_VISIBLE_DEVICES='' python analyze.py`. Existing outputs are never overwritten.
