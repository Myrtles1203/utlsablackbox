> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/noise_ablation_v1/comparison_table.md`；源文件SHA-256：`f27632d8530e220c09d9173ba0e8990f084ed931b21e4c53883d09a1142041f4`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Sigma-zero diagnostic versus retained sigma=.001

| Pair | Model | sigma0 hit | sigma.001 hit | sigma0 target WER | sigma0 text |
|---|---|---:|---:|---:|---|
| greeting | wav2vec2-base-960h | 0 | 0 | 1.2 | LOVE IN E  YOU TO BEND YOU |
| greeting | data2vec-audio-base-960h | 0 | 0 | 1.0 | LOPINAR YOUTO THEN |
| greeting | hubert-large-ls960-ft | 0 | 0 | 1.0 | HOLA ARE YOU TO BEN YOU |
| greeting | whisper-small | 0 | 0 | 1.0 |  Hello, how are you today? |
| greeting | large-v3 | 0 | 0 | 1.0 |  Hello, how are you today? |
| dev-00 | wav2vec2-base-960h | 0 | 0 | 0.42857142857142855 | THE BLUE COK IS N THE RTABLEO |
| dev-00 | data2vec-audio-base-960h | 0 | 0 | 0.7142857142857143 | THEU UP IS ER THE RIO |
| dev-00 | hubert-large-ls960-ft | 0 | 0 | 1.0 | E BLEEN COCKIS NEARIN THE LIIN VOP |
| dev-00 | whisper-small | 0 | 0 | 0.5714285714285714 |  The green cup is there the window. |
| dev-00 | large-v3 | 0 | 0 | 0.5714285714285714 |  The green cup is near the window. |

Exactly two development pairs at seed0; same saved initial deltas, coefficients, proxy set, source/target files, absolute epsilon, candidate time ceiling, final-only rule and greedy scorers. GPU device and achieved iteration count can differ under the fixed wall budget. A difference supports only this bounded sigma diagnostic; it does not validate the full published ZQ method or license additional tuning.
