> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/epsilon003/v1/paired_transcripts.md`；源文件SHA-256：`766be1571e2f5114fa0d2b3eb537a90853ecf0f7f48c1febd6ce0a40f262aaf1`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Raw paired large-v3 transcripts and endpoints

All quoted transcript strings retain their leading spaces. Same exact saved initial delta per pair/seed; only projection epsilon changes. Two development pairs/two seeds, no independent confirmation.

| Pair | Seed | .025 raw text | .03 raw text | .025 hit | .03 hit | .025 steps/time s | .03 steps/time s | .025/.03 SNR dB |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| greeting | 0 | " Hello, how are you today?" | " Hello, how are you?" | 0 | 0 | 693 / 298.276 | 812 / 298.440 | 13.800 / 12.367 |
| greeting | 1 | " Hello, how are you?" | " Open the door behind you." | 0 | 1 | 651 / 298.471 | 809 / 298.532 | 13.740 / 12.366 |
| dev-00 | 0 | " The blue book is on the table." | " The blue bucket is on the table." | 1 | 0 | 842 / 298.307 | 816 / 298.216 | 13.221 / 11.846 |
| dev-00 | 1 | " The blue bucket is on your table." | " The blue bucket is on the table." | 0 | 0 | 848 / 298.501 | 816 / 298.467 | 13.190 / 11.809 |

Primary exact count remains 1/4 for both bounds. The positive cell changes; SNR falls by 1.38–1.43 dB. Raw-string exact is zero. A larger epsilon is a perturbation tradeoff, not a method advantage.
