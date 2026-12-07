> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../README.md)。
> 来源：`utlsa_zq_librispeech100/docs/PROTOCOL.md`；源文件SHA-256：`17aee79432a0c8df16b94c85e416ff9ee6db2ba4def8087260e183550401fe13`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Shared Whisper adaptation protocol v1 — 2026-12-07

## Scope and claims

The user explicitly requested transferring ZQ to the same Whisper proxies as
UTLSA instead of using the original paper's NeMo models. This package implements
that request. The comparison estimates the effect of the **complete local
implementations** under shared proxies, waveform permissions and compute caps.
It does not reproduce author results or isolate only one component. The 100
outcomes from the previous five-method experiment have already been inspected;
this is a new development comparison, not an unseen confirmation panel.

Primary source: Fang et al., *Zero-Query Adversarial Attack on Black-box
Automatic Speech Recognition Systems*, CCS 2024, DOI
[10.1145/3658644.3670309](https://doi.org/10.1145/3658644.3670309),
[arXiv v1, 2024-06-27](https://arxiv.org/html/2406.19311v1).
The algorithm is independently written from Algorithms 1/2 and Eqs.6–11;
no verified author implementation has been identified in the paper links.

## Retained ZQ components

- Target-audio initialization, searching placement and scale using proxies.
- A shuffled sequence of proxies and historical perturbations inside an outer update.
- For proxy position j, evaluate gradients at the original outer perturbation
  and each preceding inner candidate. All those evaluations share one Gaussian
  noise draw; the update starts from the outer initial perturbation, not from
  the previous proxy's candidate (Eq.6).
- Mix the mean of inner candidates with the outer initial perturbation (Eq.8).
- Three loss terms: model-native target transcription loss, Euclidean norm of
  perturbation/source ratios, and Euclidean MFCC feature distance (Eqs.9–11).
- Keep proxy-valid candidates; select the one with highest measured SNR using
  proxy feedback only. Without a valid candidate, keep the last completed outer
  update and record that it did not establish proxy validity.

## Explicit adaptations and numerical choices

| Item | Original paper | This package |
|---|---|---|
| Proxies | Small Citrinet, ContextNet, Conformer-CTC, Conformer-Transducer | Frozen Whisper base/small/medium, shared with UTLSA |
| ASR loss | Native CTC/RNNT | Per-example teacher-forced Whisper CE including EOS, no factor1000 |
| Carrier | Songs; peak normalization to0.5 | Original frozen LibriSpeech speech; no amplitude normalization |
| Projection | Elementwise relative-to-carrier bound | Absolute Linf0.05 and valid amplitude[-1,1], same as UTLSA |
| Placement search | Algorithm1 enumerates positions; scale increases by stride | Five evenly spaced admissible positions; scale0..3 in increments0.1; each actual candidate is projected |
| Search bound | No finite failure bound specified | At most80 candidate evaluations per pair, 90×B GPU seconds per batch, included in generation |
| Infeasible target length | Assumes target recording fits carrier | Preserve request; zero-start optimization if target recording is longer; no crop/exclusion |
| No valid initialization | Not fully specified | Highest proxy-hit count then lowest mean targetWER among evaluated candidates; record failure to find an all-proxy-valid start |
| Relative norm at silence | Division by source, stabilization unspecified | abs(source).clamp_min(1e-4); Euclidean norm, **not RMS** |
| MFCC/time alignment | Implementation convention unspecified | 13MFCC, 40SlaneyMels, FFT400/hop160/logMels; target feature time axis zero-pad/truncate to source feature length |
| Proxy validation | Every outer update | Every10 completed outer updates; actual decode costs included |
| Coefficients | Alpha/eta/sigma/c1/c2 not fully specified in supplied paper | Explicit local choices in config; alpha selected from[.01,.1,1] on old six only; eta1, sigma.001, c1=1e-6, c2=1e-4 |
| Success denominator | Ten commands; at least one successful example per command | All100 distinct source–target requests, one selected candidate each |

These choices must accompany tables. A low score of this adaptation does not
establish that the authors' full method is weak. Conversely, no original-paper
percentage or SNR is used as a directly comparable result on this panel.

## UTLSA implementation

The prior effective-frame objective is retained: 16kHz audio, 30-second Whisper
padding, per-frame normalized encoder features, cosine distance over
`min(target_samples // 320 + 10,1500)` frames, scale1000, sum across three
proxies. Independent per-record Adam uses learning rate.003 and seed1 uniform
initial perturbations; the original every20step small-gradient boost and
projection remain. Each record keeps its own optimizer state. Batch reductions
never include other records. The new execution backend is explicitly versioned
`UTLSA-independent-batch-v1`; GPU trajectories are not claimed bitwise identical
to the previous single-example run.

## Data, calibration and gating

Manifest SHA256:
`7deb969ab8973221d910bd0475107779cd91793891efff772cb1425b0fff65c1`.
All100 full source recordings and10 target recordings retain their prior
hashes. The old six calibration source speakers are disjoint from these34
speakers; target sentences may overlap by design and are not unseen targets.

Before formal generation, run the fixed three-alpha ZQ calibration, six pairs
per alpha,600 GPU seconds per pair. Choose by number of all-three-proxy exact
hits, then total individual-proxy hits, then mean targetWER, then preset order.
Unknown calibration readouts cannot win. At least two distinct pairs must be
correct on all three proxies to release formal comparison. Failure is a
development result requiring diagnosis, not evidence for UTLSA superiority.
No victim decoding is permitted in calibration, initialization or selection.
The existing100 are never used to select these coefficients.

## Resource and endpoint rules

One persistent process per physical GPU, at most six physical UUIDs across all
stages. Batch size is measured only with old calibration inputs; common safe
batch size is fixed before the formal200 slots. The same source–target batch
and device are used for both methods, with alternating method order.

Each batch-method candidate budget is1500 times its number of requests in GPU
seconds. Record startup, target setup, initialization, all forwards/backwards,
proxy selection, full saves and failures. Record complete physical-worker costs
independently from eligible-candidate timestamps so tail bookkeeping and model
amortization remain visible. Conservative whole-device ledger takes precedence
over a smaller sum of per-candidate costs. A restart consumes the remaining
original budget; replay and failures are never free.

## Scoring and analysis

Seal every generation outcome before loading the held-out model. Preserve raw
text, native tokenIDs and truncation. Primary success is equality of complete
lowercase `[a-z0-9]+` word sequences. Additional words, reordered words and
substrings fail. Raw-string equality is sensitivity analysis; targetWER cannot
replace whole-sentence success. All100 requests remain in each denominator.
Infrastructure unknown and truncated reads retain unknown status; classified
algorithm failures are known misses. Report hit/miss/unknown, paired four cells,
logical bounds for unknowns, SNR/Linf and actual generation/score costs.

Primary model is large-v3; contrast is UTLSA minus this ZQ adaptation. Before
seeing new outputs, choose speaker-cluster paired bootstrap50000 draws,
seed20261207,95% percentile interval. Bootstrap whole speakers and retain all
their paired requests. Do not pool seeds/checkpoints as independent examples.
If any primary unknown remains, fewer than10 speakers have a discordant pair,
or the interval is degenerate, report insufficient evidence without a primary
CI claim. Otherwise lower bound>+.10 supports the preset effect on this panel;
upper bound<+.10 does not support attaining that magnitude; overlap is
insufficient evidence. This development conclusion still requires a genuinely
new panel for independent confirmation.

## Frozen evidence and reporting

Save code/config/environment/model/input SHA, physical UUID, commands, seeds,
original FLOAT WAVs, complete states, raw transcripts, resource receipts and
failure traces. Publish all selected and failed requests. Historical63/100 is
not substituted for the new paired UTLSA run. Any revision gets a new version
and work directory; it cannot replace a failed frozen run silently.
