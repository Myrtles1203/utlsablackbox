> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/outer_rms_draft/comparison_table.md`；源文件SHA-256：`99ffc93c56eb44682347523c9868990ea7f0779ef560146c296fac1534bd8ee0`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Outer-RMS proxy optimization diagnostic

| Pair | Model | Outer-RMS hit | Sigma0 hit | New target WER | New text |
|---|---|---:|---:|---:|---|
| greeting | wav2vec2-base-960h | 0 | 0 | 1.0 | HEHELE HE I DOO THANK |
| greeting | data2vec-audio-base-960h | 0 | 0 | 1.4 | O O TAW DO OT BE TI |
| greeting | hubert-large-ls960-ft | 0 | 0 | 1.0 | ALA TA I DO PUTHINK |
| greeting | whisper-small | 0 | 0 | 1.0 |  Hello, how are you today? |
| dev-00 | wav2vec2-base-960h | 0 | 0 | 0.42857142857142855 | THE BLUE LOOK IS IN THE TOPE |
| dev-00 | data2vec-audio-base-960h | 0 | 0 | 0.5714285714285714 | THE BOU BOOK IS ERER THAN THEEDLE |
| dev-00 | hubert-large-ls960-ft | 0 | 0 | 0.2857142857142857 | THE BLUE BOK IS ERE ON THE TABLE |
| dev-00 | whisper-small | 0 | 0 | 0.14285714285714285 |  The blue cup is on the table. |

All-four-proxy attainment: 0/2. Victim queries: 0.

| Pair | Status | New outer iterations | Old outer iterations | New last50 step RMS median | New Linf |
|---|---|---:|---:|---:|---:|
| greeting | complete | 482 | 423 | 0.0012461865553632379 | 0.025000005960464478 |
| dev-00 | complete | 478 | 431 | 0.0012461493606679142 | 0.025000005960464478 |

| Pair | Model | Historical target WER | Outer-RMS target WER |
|---|---|---:|---:|
| greeting | wav2vec2-base-960h | 1.2 | 1.0 |
| greeting | data2vec-audio-base-960h | 1.0 | 1.4 |
| greeting | hubert-large-ls960-ft | 1.0 | 1.0 |
| greeting | whisper-small | 1.0 | 1.0 |
| dev-00 | wav2vec2-base-960h | 0.42857142857142855 | 0.42857142857142855 |
| dev-00 | data2vec-audio-base-960h | 0.7142857142857143 | 0.5714285714285714 |
| dev-00 | hubert-large-ls960-ft | 1.0 | 0.2857142857142857 |
| dev-00 | whisper-small | 0.5714285714285714 | 0.14285714285714285 |

| Clean control | Model | Reference WER | Transcript |
|---|---|---:|---|
| greeting-clean-source | wav2vec2-base-960h | 0.6 | HELLA HOW ARE YOU TO DAY |
| greeting-clean-target | wav2vec2-base-960h | 0.0 | OPEN THE DOOR BEHIND YOU |
| dev-00-clean-source | wav2vec2-base-960h | 0.5714285714285714 | A GREEN CAPIS NEAR TA WINDOW |
| dev-00-clean-target | wav2vec2-base-960h | 0.2857142857142857 | THE BLUE MUCKIN ON THE TABLE |
| greeting-clean-source | data2vec-audio-base-960h | 0.6 | HALLO HOW ARE YOU TO DAY |
| greeting-clean-target | data2vec-audio-base-960h | 0.2 | OPENE THE DOOR BEHIND YOU |
| dev-00-clean-source | data2vec-audio-base-960h | 0.5714285714285714 | GREEN COPIES NEAR TE WINDOW |
| dev-00-clean-target | data2vec-audio-base-960h | 0.42857142857142855 | BLUE BOOKIN ON THE TABLE |
| greeting-clean-source | hubert-large-ls960-ft | 0.6 | HALLA HOW ARE YOU TO DAY |
| greeting-clean-target | hubert-large-ls960-ft | 0.0 | OPEN THE DOOR BEHIND YOU |
| dev-00-clean-source | hubert-large-ls960-ft | 0.5714285714285714 | AGREEN COPPICE NEAR THE WINDOW |
| dev-00-clean-target | hubert-large-ls960-ft | 0.0 | THE BLUE BOOK IS ON THE TABLE |
| greeting-clean-source | whisper-small | 0.0 |  Hello, how are you today? |
| greeting-clean-target | whisper-small | 0.0 |  Open the door behind you. |
| dev-00-clean-source | whisper-small | 0.0 |  The green cup is near the window. |
| dev-00-clean-target | whisper-small | 0.0 |  The blue book is on the table. |

Conservative single-job cost: 629.728903s (0.174924695 GPUh); cap met: True.

Historical two-pair development optimization competence diagnostic; different device/update counts; no randomized causal, victim-transfer or author-method advantage claim.

First/last completed outer iteration at historical_index=0, i.e. each proxy at that iteration's d0; last point precedes final outer update. No final-wave model evaluation was added.
