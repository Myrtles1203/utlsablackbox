> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/union_window/protocol.md`；源文件SHA-256：`28da806ddf60f6d53799de4856070f0ea179f366a6a3bc8db24a8f7408490c66`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# UTLSA-union-window-v1: adaptive public-development window diagnostic

This version was selected **after using the reviewed A18/E2 development
feedback**, before any new union-window output. At 300 seconds large-v3 had
0/6 exact hits for original UTLSA, 0/6 for CE-sum and 1/6 for full-frame, on pair
05. Full-frame removed extra output on that pair but pair 06 lost its target
and produced “The last one”. CE-sum reached the targets on 5/3/3 proxy cases.
These observations motivate one fixed window-boundary candidate; they do not
predict success or form independent confirmation. `selection_feedback.json`
preserves this selection history. Root has not yet reserved or released GPU
work for this version.

Change only the loss-window length from
`min(target_samples//320+10,1500)` to
`K=min(max(source_samples,target_samples)//320+10,1500)`.
Both encoder computations still retain all 1500 positions. The actual archived
`set_target` stores the complete target embedding; it does not slice it to K.
Call its original `set_target(mask=False)` once, verify the complete 1500-position
shape, then assign the fixed K to `valid_frames`. Reuse the original forward
without edits: normalized per-position cosine similarity, the prefix mask,
sum divided by `mask.sum()+1e-8`, and `(1-mean)*1000`. Thus target features are
identical to the original prefix method; no feature recoding, crop, extra
encoder, changed scale or alternative averaging is introduced. Source samples
come from the sealed pair and are checked against the copied actual WAV,
without rounded durations. A stage-local backend closure passes this metadata
to objectives without reassigning any historical module global.

The question is whether covering both actual durations lies between the target
prefix and excessive padding alignment. It does not assume the source tail had
zero gradient: the encoder remains full length and can mix information across
positions. For source length ≤ target length, including public-dev-02, K equals
the original rule and CPU loss, waveform gradient and Adam update must be exactly
identical. A repeated result on that pair can reflect timing/runtime variability;
it is neither a new loss condition nor an independent sample.

Use exactly the six A18 public-dev pairs, target recordings/text, tokens and
saved seed-0 UTLSA initial-state files. Copy all input WAVs, tokens and initial
files byte for byte. Do not read test-clean, historical test outputs or the old
60-pair confirmation panel. Keep ε=.025, Adam lr=.0015/defaults, base/small/medium,
gradient summation, the original low-gradient boost, both projections,
FP32/SDPA/TF32-off and the original English/transcribe greedy readout. The
unchanged A15 update is called directly. Its first-two-update finite/nonzero
proxy checks run inside the same formal trajectory; continue without a restart,
new initializer or intermediate ASR.

One fixed attempt per pair gives 6 new trajectories, each 300 seconds with
input/setup/target encoding/optimization/full saves all charged. Use A18's
original run_trajectory, clock, common five-second commit policy, reserve,
atomic state/WAV/receipt, endpoint selection and recovery unchanged. Select the
last complete updated commit at or before 100/200/300 seconds; no initial-only
candidate, crossed-cutoff backfill or result-based choice. Preserve complete
Adam/RNG/state, objective calls, steps, window identity, raw FLOAT WAV hashes,
I/O cost, known failures and infrastructure unknowns. Blind resume uses only
the same checkpoint/seed and remaining cumulative externally closed allocation;
algorithm failures receive no retry. Final unknown closure is immutable.

Pair order is the existing order, in two sequential GPU3 blocks (pairs 1–3,
then 4–6), on the already idle RTX 3090 at its existing 300W setting. Each block
has a proposed all-inclusive 1080-second external cap and scoring has 720 seconds:
2880 seconds = .8 GPU h, not yet reserved/released. All imports, loads, failed
attempts and saving count. No separate smoke job or additional hyperparameter
search. Root owns device release and all budget accounting.

Seal all six trajectories and 18 endpoint slots before any new proxy/victim
readout. Score all 18×4=72 planned slots using the original A18 scorer. Keep
every failed/unknown slot and the fixed six-pair denominator. Primary readout
remains whole normalized English word-sequence exact match at 300 seconds;
100/200 seconds, raw strings, tokens, WER, steps and waveform diagnostics are
supplementary. Never replace actual ASR with reference text.

After new generation closure, bind the original A18 UTLSA 72 endpoint rows and
E2 full-frame 72 endpoint rows, without decoding again. Preserve original
input/candidate/score-slot seals, canonical snapshots, raw ledger and raw row
SHAs and prior cost ownership. These 144 rows add no new query, generation or
cost. The three-window table has 216 rows; original results are never relabeled
as union-window or overwritten. CPU preparation does not import those rows;
the already used feedback is explicit above.

This remains a six-pair adaptive development comparison of loss ranges under
equal wall-clock cost. It does not isolate update count or timing randomness,
offer population inference or establish a method advantage. No new samples,
mask selection, learning rate/noise/ε change or restart is permitted. After
this fixed batch, if there is no signal across different pairs, stop this
branch rather than extend a grid. Only ≥2 different pair hits and ≥2/6 more
hits than the prespecified RGE comparison can lead root to consider an
independent seed repeat; a single pair cannot advance confirmation. Unresolved
unknowns cannot provide positive evidence. The original full-sequence primary
and the final +10pp confirmation criterion remain unchanged.
