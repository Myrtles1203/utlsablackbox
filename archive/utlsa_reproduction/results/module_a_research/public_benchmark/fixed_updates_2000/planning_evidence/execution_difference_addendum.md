> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/fixed_updates_2000/planning_evidence/execution_difference_addendum.md`；源文件SHA-256：`75d3691169bebf720e445586d6545760c9ce0bd1a11bf3f219bb4f6849baa292`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Latest execution-contract difference

This is an append-only clarification of the root's newer design. The v1 files
and hashes remain unchanged. No estimator, model or GPU job was rerun.

For pair i, root will continue the existing UTLSA full checkpoint to complete
update2000 in a **new independent anchor job**. Define
`tau_i = 300 seconds old nominal allocation + new anchor job clock`.
The new job clock includes process imports, three proxy model loads, checkpoint
restore, target setup, updates and complete saves. It is **not** the old actual
saved-prefix elapsed plus continuation time used by v1. The old unsaved tail
remains charged only in the original physical cost; it is not a refund or
additional restored computation.

All42 pair/method continuations use independent workers. Each of the other six
methods receives the same per-pair cumulative nominal time tau_i. Thus its new
allowance is tau_i−300, equal to that pair's actual new anchor clock. Root will
first measure the six anchors under the2.5GPUh guard, then determine exact
comparator budgets. This document requests no cap change and makes no sample
or method reduction.

The four UTLSA anchor commits are1000/1500/1800/2000 updates. Their four elapsed
times determine corresponding same-time comparator cuts. Four models read all
42 trajectories at four cuts: **672 new decode slots =7×6×4×4**. V1's168-slot
single-endpoint assumption is superseded. Old raw rows/clean controls retain
their original costs and generate zero new queries when imported.

The original rate evidence comes exclusively from GPU3/RTX3090 at300W. The new
possible cards are GPU0/1 at220W and GPU2/3 at300W. Original UTLSA progress
suggests0.5491–0.6690seconds/update across the six pairs and the three recorded
rate windows. It includes the original normal commit cadence. It does not
measure the new220W execution speed or full-state restore time.

Using only arithmetic on unchanged v1 rows, original-rate UTLSA continuation
work for all six anchors is1.571405–1.589346GPUh (central1.587033h). This contains
original target/setup as a proxy and an extra final-save allowance; it excludes
new independent-worker imports/model loads and unmeasured restore overhead.
Seven times that work is10.999832–11.125419GPUh (central11.109228h), before those
anchor-job overheads are multiplied across equal-time comparators and before
672-slot scoring. This is a planning reference under old hardware rates,
**not a predicted upper bound or a reservation**.

V1's shared0.10h loading/scoring allowance and its+10%/+15% illustrative cap
arithmetic are superseded:42 independent workers,672 readouts and mixed power
limits require actual anchor clocks and a separately specified scoring budget.
Four GPUs change elapsed completion time and may change per-update rates; GPUh
must sum all actual jobs. Same-pair same-card assignment is root-owned. No new
GPU timing is fabricated here and no budget ledger was readjusted.

Historical result remains: the bounded local audit does not substantiate
“about1800 updates,4/6 large-v3 transfer successes on six independent pairs”.
The nine local-transfer results give4/9 word-sequence hits on one pair across
1500/2000/2500/3000-step configurations. The small-proxy decoder-CE4/6 comes
from three pairs×two seeds at478–663 updates; large-v3 for the same arm is0/6.
The one greeting trajectory's15 checkpoints1800–2500 all fail. An external
origin for the remembered statement remains unidentified.
