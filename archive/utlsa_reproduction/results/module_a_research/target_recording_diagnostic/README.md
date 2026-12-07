> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/target_recording_diagnostic/README.md`；源文件SHA-256：`12aa94939b48bc17a5616ae4292b53c091e6dee4a533bfa075ef2af16ec9c22f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Target-recording recognizability: exploratory diagnostic

Five development pairs, two seeds each; no new model queries or exclusions.

| Objective | Model | Desired target exact / 10 | Clean-target decode agreement / 10 | Wrong clean-target cells | Wrong clean decode copied |
|---|---|---:|---:|---:|---:|
| masked_encoder | base | 3 | 5 | 6 | 2 |
| masked_encoder | small | 5 | 6 | 2 | 1 |
| masked_encoder | medium | 9 | 9 | 0 | 0 |
| masked_encoder | large-v3 | 2 | 2 | 2 | 0 |
| full_encoder | base | 1 | 3 | 6 | 2 |
| full_encoder | small | 2 | 2 | 2 | 0 |
| full_encoder | medium | 2 | 2 | 0 | 0 |
| full_encoder | large-v3 | 0 | 0 | 2 | 0 |
| decoder_ce | base | 10 | 4 | 6 | 0 |
| decoder_ce | small | 8 | 6 | 2 | 0 |
| decoder_ce | medium | 9 | 9 | 0 | 0 |
| decoder_ce | large-v3 | 0 | 0 | 2 | 0 |

The feature objective can sometimes reproduce a proxy's erroneous target-audio readout. This helps distinguish matching target acoustics from matching intended text; it does not explain all transfer failures. The clean target is fully recognized by medium on all five pairs, but that alone does not ensure large-v3 transfer.

Reproduce: `python analyze.py` from this directory. Raw text and input/code SHA-256 are in `summary.json`.
