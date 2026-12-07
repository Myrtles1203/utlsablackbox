> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/ablations/protocol.md`；源文件SHA-256：`034fe98835fb5345c230b45ab4bee1ca8e9a5f52945d3f386850a731fd21f111`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# E2 public-development mechanism ablation, prospective v1

Registered during A18 generation, before reading its formal ASR outputs. CPU
preparation does not authorize a GPU job. Root decides whether to run after A18
and issues a release bound to this stage seal and independent review.

Use exactly the six complete public-dev pairs, target recordings, target texts,
tokens/EOS and models sealed in `runner/stages/dev-v1`. Do not read historical
test outputs, test-clean, or the old synthetic confirmation panel. Copy each
source/target WAV and its corresponding saved seed-0 UTLSA initial-state file
byte for byte. There is no new random draw, replacement pair, restart or target
selection. Both new arms share that pair's exact original initial delta, Adam
state and waveform SHA. State and trajectory identities name the new arm.

| Arm | Registered loss | Only intended objective change relative to UTLSA |
| --- | --- | --- |
| `ce_sum` | A10 `decoder_ce`, native decoder mean CE ×1000, accumulated across the same three proxies | Target text replaces target-recording feature alignment and adds decoder computation |
| `full_frame` | A10 `full_encoder`, original target-waveform cosine loss | `mask=False`, all 1500 encoder positions instead of the effective target prefix |

Both arms call the unchanged A15 `update` function. Keep base/small/medium,
ε=.025, Adam lr=.0015 and its original defaults, summed proxy gradients,
every-20-step low-gradient boost rule and exact two projections. Retain local
FP32/SDPA, TF32 off, English/transcribe greedy readout and the original decoding
configuration. No models are loaded during preparation. The first two complete
updates use A15's finite/nonzero per-proxy-gradient assertions **inside the same
formal 300-second trajectory**; their work counts toward the budget and the
trajectory then continues without restarting. No intermediate ASR is allowed.

The fixed matrix is 6 pairs × 2 arms × seed0 = 12 new trajectories. Each arm/pair
has 300 seconds, including input reads, initializer restoration, objective setup,
target precomputation, optimization, saving and selection. Pair order is the
existing pair order. Within pairs the order alternates CE/full, full/CE; block0
contains pairs 1–3 and block1 pairs 4–6. Both blocks run sequentially on the
already unused RTX 3090 GPU3 at its existing 300W setting. Do not change power
or touch another process. Each block's proposed all-inclusive external cap is
2160 seconds; new scoring is capped at 720 seconds: 5040 seconds = 1.4 GPU h
total, including imports, model loads, failed attempts and any blind resume.
Root owns the reservation and global accounting. No separate smoke budget or
UTLSA regeneration is proposed.

Use A18's original `run_trajectory`, full-state/WAV atomic commit, durable
receipt, deadline clock, update and backward checks, reserve and common
5-second commit cadence without changes. Retain the first full update, cutoff
reserve and final eligible commits. For 100/200/300 seconds select the last
complete, durably committed updated waveform at or before the cutoff; a long
update/save crossing a cutoff cannot backfill it. Setup and all commit I/O are
charged. No initial-only candidate qualifies. Preserve Adam, delta, RNG, update
counts, original loss/gradient diagnostics, every actual proxy call, checkpoint
cost, failures and raw FLOAT waveforms. Unknown interruption recovery restores
only the same last full checkpoint and charges cumulative externally closed
time including lost work. Algorithm failure receives no retry. Final
`--seal-unknown` retains unknown slots and prevents later generation.

All 12 trajectories and 36 endpoint slots must be accounted for and sealed
before any new proxy or victim decode. New scoring uses A18's unchanged scorer
and records all 36 × 4 = 144 slots, retaining failed/unknown generation and readout
slots in their fixed denominators. No reference text may substitute for a model
transcript. Whole normalized word-sequence exact match is primary; raw text,
tokens, target WER and committed steps remain available. 300 seconds is the
primary descriptive budget; 100/200 seconds are supplementary.

After both generation seals exist and A18's external jobs have closed, a separate
CPU `bind-a18` command locks the current A18 recovery SHA and raw ledger/file/row
SHAs. Import its 72 UTLSA endpoint scores and 48 clean-control scores unchanged;
do not decode them again. Preserve original input/candidate/slot seals, original
row identities and A18 cost ownership. These 120 imported rows add zero new
queries, trajectories or E2 GPU cost. Preparation does not wait for or inspect
these still-unavailable transcripts. Joined descriptive analysis contains all
264 slots and six pair units per arm/model/endpoint, with complete, known-failed
and infrastructure-unknown counts and per-pair steps/text.

This is exploratory mechanism evidence on six selected development pairs. It
does not use the RGE advancement rule, the +10pp confirmation criterion,
population inference or a significance claim. Full-frame controls loss position
range. CE additionally changes target representation, decoder work and the
target-recording requirement; it compares registered loss schemes at equal
time, and does not isolate information source, encoder/decoder causality or
update count. Same-cost trajectories may complete different numbers of updates.
No current A18 output is used to tune this matrix or code.
