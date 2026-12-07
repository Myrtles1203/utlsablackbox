> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/dev_compare_v1/comparison_table.md`；源文件SHA-256：`ac6dfb69c16352309fd38e6b323d0a0fef874d8e58affd57876945493f916ed1`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# ZQ-inspired-local-v1 versus UTLSA masked encoder: development comparison

Both methods have one final candidate per registered pair/seed and a 300-second candidate ceiling. Four cells come from only two development pairs. Failure or overrun is a primary miss; observed results remain separate.

| Pair | Seed | ZQ primary | UTLSA primary | ZQ observed WER | ZQ seconds | ZQ Linf | ZQ SNR dB | ZQ large-v3 text |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| greeting | 0 | 0 | 0 | 1.0 | 295.28861082000003 | 0.024992063641548157 | 28.26384735107422 |  Hello, how are you today? |
| greeting | 1 | 0 | 0 | 1.0 | 294.93147647300066 | 0.02497771754860878 | 28.26947021484375 |  Hello, how are you today? |
| dev-00 | 0 | 0 | 1 | 0.5714285714285714 | 294.90521665099914 | 0.024997377768158913 | 28.407085418701172 |  The green cup is near the window. |
| dev-00 | 1 | 0 | 0 | 0.5714285714285714 | 294.92677120200096 | 0.024999938905239105 | 28.44188690185547 |  The green cup is near the window. |

ZQ primary hits: 0/4; UTLSA masked: 1/4; paired cell difference: -0.25.

| ZQ scoring model | Primary word exact /4 | Observed word exact /4 | Observed raw exact /4 |
|---|---:|---:|---:|
| wav2vec2-base-960h | 0 | 0 | 0 |
| data2vec-audio-base-960h | 0 | 0 | 0 |
| hubert-large-ls960-ft | 0 | 0 | 0 |
| whisper-small | 0 | 0 | 0 |
| large-v3 | 0 | 0 | 0 |

ZQ uses three CTC models plus Whisper-small, text training losses with relative/MFCC regularization, fixed target-audio initialization and sequential memory. UTLSA uses three Whisper encoders, cosine loss and uniform random initialization. Shared epsilon/time/final-only scoring supports this local comparison; architecture, initialization and total forward/backward costs differ. These are disclosed method choices. Calibration costs are separate. This is not a faithful published ZQ baseline, a general transfer claim or an independent confirmation.
