> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/optimization_assessment_v2/REPORT.md`；源文件SHA-256：`82bf22cf8c082586304d2c0274c194f2d4722e28e4ef199dc68c069ae32185af`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Optimization assessment of ZQ-inspired-local-v1

**The stored implementation follows the verified sequential-memory update; no sign/history/averaging bug was found.** All six negative trajectories use little of the available waveform RMS budget, late updates are small, and projection removes almost no late first-proxy step energy. A one-time common alpha calibrated on an unusually large noiseless CTC gradient does not keep comparable steps across models or through time. This is an observed scale limitation of the local adaptation; it is not yet a causal explanation of its zero target hits.

The highest-information next correction is a single explicit change to control inner-step RMS in waveform units, described below. Changing more noise/regularizer coefficients now would mix explanations. No GPU work, ASR model inference, decoding, new candidate generation, or coefficient changes occurred. Existing archived artifacts were used read-only and were not modified.

## Code and algebra audit

Primary-equation facts are reused from the previously verified source audit and parent protocol: [ZQ-Attack v1, Equations 6–11](https://arxiv.org/html/2406.19311v1#S4). This audit did not retrieve new material or claim recovery of author code/parameters. Relevant source files are SHA-bound in consumed_paths_sha256.json.

For proxy position j, the code makes each saved history point a detached leaf, evaluates the same proxy and the same Gaussian draw at d0..d(j-1), computes the raw gradient mean over those j points, and sets `dj=project(d0-alpha*mean_gradient)`. It then uses `delta_next=project((1-eta)*d0+eta*mean(d1..d4))`. The saved gradient count is j per proxy, ten per completed outer iteration. It subtracts the targeted training loss gradient. No sign operator, Adam, previous-delta chaining, accidental extra history divisor or cross-proxy backpropagation appears. See adapter.py:309–354. This agrees with the verified Eq6–8 mechanism subject to the disclosed public projection/local loss choices.

In the absence of projection, the outer displacement is `-eta*alpha*(sum_j mean_history_gradient_j)/4`. Thus the nominal pilot .0025 RMS simple-mean step becomes .00125 after eta=.5, even before sequential history changes its gradients. Eta is part of the registered update, not a missing-gradient bug. The inner and outer means do not multiply to an unintended 1/10: each proxy's history average is intentional and the four-proxy average is intentional. Projection of the outer convex mixture is mathematically redundant in exact arithmetic because all d values are already feasible; its presence does not explain the lost step scale.

Eq9–11 use ASR training loss, elementwise relative perturbation L2 and MFCC distance. Here each term receives the same clipped noisy waveform, the relative denominator remains the clean carrier, and all model parameters are frozen while waveform normalization/features remain differentiable. CTC sum-NLL is divided by target-label count (24 greeting / 29 dev-00), with feasible 117/101 output frames and no blank/unknown target. Whisper predicts ordinary target text plus EOS after the correct masked language/task prefix; its CE is a mean over 7/9 predicted tokens. These are valid targeted training objectives, but their token types, objectives and acoustic Jacobians differ. Equal per-token loss does not equalize waveform gradients. See adapter.py:97–177, 180–243, 246–283 and inventory.json.

Public absolute Linf .025 replaces paper-relative clipping; RMS reductions, floor1e-4, exact MFCC settings/alignment, local CTC+Whisper model set, fixed aligned-target initialization and final-only selection are documented adaptations. The paper's successful initializer/search and original NeMo set are absent. They can affect attainable solutions, so these negatives cannot evaluate the full original method. The fixed text objective also does not guarantee greedy output even when its likelihood improves.

## Actual update and projection measurements

Every completed outer update and first-proxy step was read, not just favorable checkpoints. Projection norm retention uses the known raw first-step norm `alpha*logged_gradient_RMS`; it never inverts clipping or recovers a cleared gradient vector. Bound fraction means samples within 1e-7 of either perturbation bound.

| Condition | Pair | Seed | Outers | First outer RMS | Last-50 median outer RMS | Final delta RMS | Max completed-outer bound fraction | Late first-proxy norm retained (median) | Net/path |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| sigma001 | greeting | 0 | 479 | 5.17e-05 | 1.97e-05 | 0.003412 | 0 | 0.999996 | 0.154 |
| sigma001 | greeting | 1 | 482 | 0.000128 | 2.2e-05 | 0.003410 | 0 | 1.000000 | 0.159 |
| sigma001 | dev-00 | 0 | 471 | 5.06e-05 | 2.53e-05 | 0.003230 | 0 | 1.000000 | 0.152 |
| sigma001 | dev-00 | 1 | 475 | 6.91e-05 | 1.99e-05 | 0.003217 | 3.07e-05 | 0.999979 | 0.169 |
| sigma0 | greeting | 0 | 423 | 0.000623 | 2.03e-05 | 0.003301 | 0 | 1.000000 | 0.162 |
| sigma0 | dev-00 | 0 | 431 | 0.000483 | 2.1e-05 | 0.003145 | 3.07e-05 | 0.999962 | 0.163 |

Across 2761 completed outer steps, last-50 median displacement is 1.97e-05–2.53e-05 RMS: approximately 49.5–63.6 times below the pilot's nominal post-eta .00125. This comparison diagnoses scale drift; it is not a claim that maintaining .00125 would succeed. Actual final perturbation RMS is .003145–.003412, and the maximum completed-outer bound fraction is 0.0000307 (one sample in dev-00). Final SNR is around 28 dB. A large Linf budget can remain mostly unused even when one sample approaches it.

Sigma0's first CTC step does clip: greeting raw RMS .006130 becomes .004619 (75.34% retained; 1.334% endpoint samples at the bound), and dev-00 .004399 becomes .003865 (87.85%; .794% bound). Those initial peaks do not persist: the last-50 median first-proxy norm retention is at least .999962 for all six runs. No sampled noisy input clips at audio [-1,1], and both source maxima plus epsilon are below 1, so audio clipping is inactive even without noise. Only first-proxy raw projection loss is identifiable exhaustively; the other raw projected vectors were not saved and are not inferred.

Net displacement is only 15.2–16.9% of summed outer-step path RMS. Consecutive outer-step cosine medians are .033–.056 for sigma=.001, and -.189/-.0948 for sigma0 greeting/dev-00. This indicates changing or oscillating directions; small steps alone are not proved to be the only limit. In the three sampled outer iterations, the first three projected proxy directions retain .559–.924 of the sum of their norms; late values are .573–.639. Their angles are mostly near orthogonal, rather than nearly equal and opposite. The fourth vector is cleared and excluded, so no exact whole-ensemble cancellation ratio is claimed.

## Components and model asymmetry

The noiseless greeting pilot ASR gradient RMS is 47.677 (wav2vec2), 5.637 (data2vec), 61.053 (HuBERT) and .17176 (Whisper): a 355.5× largest/smallest ratio. Alpha=.00012858 is set once using the RMS of their combined mean at the initial point, before noisy/history evaluation. It is not adapted later and does not normalize a proxy's step. This lets large CTC initial gradients determine a common learning rate that gives much smaller direct Whisper steps. It also explains why similar CE loss numbers are not a balanced ensemble. c1/c2 clipping preserved 1 and10, so the requested unconstrained .1 component scale was not met, but that fact alone cannot diagnose dominance later.

All 180 selected points replayed saved noise SHAs. At the 108 points retaining a partial gradient accumulator, its difference supplies an approximate total gradient; subtracting CPU-computed regularizers estimates the ASR component. The remaining 72 directions are marked unavailable. Reported component distributions weight these sampled points, not independent examples, and some proxy/phase groups are sparse.

| Condition | Phase | Family | Points | ASR grad RMS median | Weighted regularizer/ASR RMS median | ASR vs regularizer cosine median | Actual outer descent vs ASR cosine median |
|---|---|---|---:|---:|---:|---:|---:|
| sigma001 | early | CTC | 18 | 1.5475 | 0.423 | 0.001 | 0.242 |
| sigma001 | early | Whisper | 6 | 0.3392 | 2.051 | -0.002 | 0.071 |
| sigma001 | mid | CTC | 19 | 0.6488 | 0.336 | -0.001 | 0.435 |
| sigma001 | mid | Whisper | 5 | 0.2673 | 0.889 | -0.003 | 0.135 |
| sigma001 | late | CTC | 16 | 0.5241 | 0.456 | 0.002 | 0.488 |
| sigma001 | late | Whisper | 8 | 0.1665 | 1.378 | -0.010 | 0.152 |
| sigma0 | early | CTC | 8 | 5.2778 | 0.104 | -0.004 | 0.048 |
| sigma0 | early | Whisper | 4 | 0.1990 | 2.291 | 0.011 | 0.007 |
| sigma0 | mid | CTC | 8 | 1.1234 | 0.102 | 0.003 | 0.331 |
| sigma0 | mid | Whisper | 4 | 0.4822 | 0.205 | -0.061 | 0.119 |
| sigma0 | late | CTC | 11 | 0.6270 | 0.146 | -0.014 | 0.373 |
| sigma0 | late | Whisper | 1 | 0.2698 | 0.356 | -0.136 | 0.176 |

Regularizers are consequential for the weaker Whisper gradient: sigma=.001 sampled median regularizer/ASR is 2.05 initially and1.38 late, versus .423/.456 for CTC. However the ASR/regularizer cosine is mostly near zero, not strongly negative; the gradients often add in unrelated directions. Sigma0 mid/late regularizer influence is smaller (CTC medians .102/.146; Whisper .205/.356, with only one recoverable late Whisper point) and all targets still fail. Therefore neither universal penalty domination nor destructive penalty cancellation is established. At most this identifies a substantial, model-specific auxiliary influence and a reason that globally calibrated weights do not balance this ensemble.

The relative-amplitude penalty is especially tied to near-silence: 29.94% of greeting samples and25.29% of dev-00 samples use the floor1e-4. At sampled middle/late points, 97.4–99.9% of the relative-gradient squared norm lies on those floored samples. This is a concrete consequence of the local denominator convention. It does not imply that most ASR signal lives on those samples, nor that changing the floor would improve target attainment.

Each proxy's text loss falls between its first and last logged call (per-run full distributions are in the trajectory JSONs), yet actual greedy proxy targets are all missed. These are expected distinct endpoints: CTC sums over alignments; Whisper teacher-forced CE uses a supplied target history; unwarped MFCC alignment concerns spectral resemblance, not a transcript. The code optimizes target likelihood plus penalties, not exact greedy match or a differentiable alignment to the target sentence. The sampled first-order outer directions generally descend ASR but sometimes do not (notably some sigma0 CTC points); nonlinear loss or next-point progress cannot be concluded from a dot product alone.

## One recommended later correction, not executed

The most informative cheap alternative is **RMS control of each current proxy/history-averaged total gradient step**, leaving the existing gradient direction, sequential memory, sigma0 baseline, losses, saved initial delta, absolute bounds and final-only rule fixed. In a newly registered version replace only `alpha*gbar_j` by `rho*gbar_j/RMS(gbar_j)` at each inner update, failing on a nonfinite/near-zero norm. Root should preregister one rho in waveform units before execution, using the prior pilot's declared intended step fraction as the source rather than victim transcripts; this assessment creates no coefficient file or selected value. This makes the targeted intervention the step scale and its equality across proxy units, not a simultaneous penalty or proxy redesign. It is a local optimization alternative and cannot be called the original Eq6 update.

Start with one predeclared historical greeting/seed0 candidate, the same saved initializer, one capped budget and final proxy-only readout; no victim query is needed to establish optimization viability. Retain the current sigma0 result as comparator and record update RMS, projection loss, proxy training objective and final greedy targets. If greater controlled motion still cannot attain proxy targets, that weakens step-scale mismatch as the sufficient explanation. If projection/oscillation worsens, retain the failure and stop; do not adjust rho or start a grid automatically. A successful proxy readout would only justify reviewing a later transfer experiment, not prove transfer or broad superiority. This proposal remains subject to a separate root registration/budget grant.

Why this one: persistent clipping is not observed; removing Gaussian alone did not rescue targets; scalar penalty dominance is mixed and model-dependent; initial model gradients span355.5× under a common alpha, and late steps are approximately50–64× below the initial nominal simple-mean outer scale. Controlling waveform step units tests a measurable optimizer weakness while retaining the objective. It does not guarantee the direction or multi-objective problem is solvable. No implementation bug requires silently repairing the old results.

## Reproducibility, validation and limits

CPU execution examined 5719 source/audio/trace/checkpoint paths; 1778 consumed paths match a preexisting completed closed seal. The original sigma=.001 comparison did not originally seal all intermediate traces, so the assessment records their current consumed hashes without backdating them. Sigma0 checkpoints are covered by its prior closed seal. Complete consumed identities are in consumed_paths_sha256.json. Source/target bytes match the registered manifest; frozen adapter.py and run.py match inventory.

Noise, proxy and historical-index checks passed at all180 sampled points; completed-outer continuity and iteration counts passed. Largest reconstructed total-RMS difference from the logged FP32 value is 6.84e-07; CPU/GPU relative and MFCC loss differences are at most 4.58e-05 and1.91e-06. These discrepancies bound the observed replay agreement, not arbitrary derivative error. No cleared gradient is reconstructed through a clamp. The sampled component analysis does not cover every point, the fourth projected proxy direction is unavailable, and no new model forward tests directions away from saved states.

Assessment internal CPU wall: 21.338 seconds; GPU seconds0; pretrained models loaded0; CUDA initializedfalse. `/usr/bin/time` additionally includes interpreter/import overhead. All old code/results are read only. Reproduce in a fresh copy/output directory because the script preserves existing outputs:

```bash
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' /usr/bin/time -v -o cpu_run.time python assess.py > cpu_run.log 2>&1
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python write_report.py
```

assessment.json contains six summaries; each sigma-condition/pair/seed JSON contains every completed-outer/first-proxy measurement and the sampled component records; aggregate_measurements.json holds the compact family/phase comparison. measurement_plan.md fixes the measurement scope. assessment_seal.json binds the final artifacts and consumed-file manifest.
