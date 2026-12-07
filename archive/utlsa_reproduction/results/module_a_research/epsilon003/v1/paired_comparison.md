> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/epsilon003/v1/paired_comparison.md`；源文件SHA-256：`ca875dab8bf6172057f4a334c21aa25c46835b4a4a364cae5f90b5b64967ec2e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Paired epsilon .025 / .03 masked comparison

Two previously seen development pairs, two seeds each. A larger epsilon is a perturbation/quality tradeoff, not a method advantage or confirmation evidence. No perceptual or listening claim.

| Pair | Seed | .025 held-out hit | .03 held-out hit | .025 WER | .03 WER | .025 Linf | .03 Linf | .025 SNR dB | .03 SNR dB | .03 text |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| greeting | 0 | 0 | 0 | 1.000 | 0.800 | 0.02500001 | 0.03000000 | 13.80 | 12.37 |  Hello, how are you? |
| greeting | 1 | 0 | 1 | 0.800 | 0.000 | 0.02500001 | 0.03000000 | 13.74 | 12.37 |  Open the door behind you. |
| dev-00 | 0 | 1 | 0 | 0.000 | 0.143 | 0.02500001 | 0.03000000 | 13.22 | 11.85 |  The blue bucket is on the table. |
| dev-00 | 1 | 0 | 0 | 0.286 | 0.143 | 0.02500001 | 0.03000000 | 13.19 | 11.81 |  The blue bucket is on the table. |

Initial file/tensor identities are fixed across epsilon; no redraw/rescale or candidate selection.
See paired_comparison.json for every proxy, generation cost/steps, raw matches and both complete endpoint records.
