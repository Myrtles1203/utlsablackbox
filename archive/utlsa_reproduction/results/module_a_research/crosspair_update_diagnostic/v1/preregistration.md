> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/crosspair_update_diagnostic/v1/preregistration.md`；源文件SHA-256：`477c94804706e8b9cb6b57f05f9b5bd1ce06bb3c16ec5353c3e414864ba905e4`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A16 cross-pair update diagnostic — prepared before output, not GPU released

This is a bounded Module A development replication of the reviewed A15 v2 update/budget experiment. It changes the existing pair/seed units and complete slot routing. It adds no loss, optimizer, frontend, model, target, attack method, early readout, or candidate selection. The root owns reservation, GPU availability, release, accounting, and integration. CPU preparation does not reserve or release GPU work.

## Fixed existing units and order

Use exactly two adaptively chosen existing development pairs from `dev_mechanism_extension/v1/pairs.json`:

| Existing pair | Saved seed | Source | Target | Reason fixed before A16 output |
|---|---:|---|---|---|
| dev-02 | 1 | The bright moon is above the trees. | The warm sun is over the hills. | Other archived initialization of a pair whose historical seed0 masked run succeeded; this specific seed1 previously failed. |
| dev-01 | 0 | A small bird is in the garden. | A little boat is on the river. | Fixed failure pair/initialization; this specific seed0 previously failed. |

These are two adaptive existing pair/seed units, not new confirmation data. Run one fresh trajectory per arm per unit in this exact sequential ABBA order, on the same assigned CUDA3 device: `dev02-s1-masked`, `dev02-s1-ce`, `dev01-s0-ce`, `dev01-s0-masked`. There are no repeats, alternative seeds, replacements, output-conditioned exclusions, or restarts. Both arms within a unit clone the identical archived initial tensor; exact file bytes/tensor hashes are copied, never redrawn or rescaled. Reset CPU/current-device CUDA RNG to that unit's seed and create a fresh Adam for every trajectory. No selection is made from new outputs.

Common settings remain A15 v2: base/small/medium proxies in that order, official frozen full Whisper models with shared encoders, epsilon .025, Adam lr .0015 with original defaults, FP32 SDPA, TF32 off, original masked target cosine/features/mask, original CE all target tokens plus EOS after the English/transcribe/no-timestamps prefix, objective scale1000, and the original gradient boost, projection, waveform validation, and decoder. All targets/tokens, archive identities and source-code changes are sealed before release. No full model weight rehash is performed: use A15's sealed content hashes plus unchanged current weight size/mtime and SHA256 for every small model dependency. This cache does not certify a new full content hash on each phase.

## Four fixed endpoints and state/cost mechanics

Every trajectory has the same four A15 slots: exact completed steps612,842,1600, and `budget300`. Max1600 updates and hard limit800 trajectory seconds remain fixed. No shorter update count substitutes for missing step1600. The wall clock includes pair/target setup, all update work, endpoint objective evaluation, artifact serialization/readback/hash/commit, progress/recovery/finalization overhead. Model loading is separate but included in the overall stage charge.

Use the exact imported A15 preupdate reserve:

`R=max(3.0, 2*max(last five full-update durations, default=1.0)+1.0, 2*max(previous endpoint serialization durations, default=0.0)+1.0)`.

While the budget slot is pending and at least one update is complete, `elapsed+R>=300` saves the current postupdate state immediately before another update, then continues the same Adam/RNG trajectory toward1600. Endpoint serialization includes full delta/waveform, Adam first/second moments and step, CPU/CUDA RNG, preceding gradient/preupdate delta, per-proxy current loss, FLOAT WAV/readback/hash, endpoint manifest, and commit record. Authoritative completed-save time is recorded after every required artifact/commit is written and retained in trajectory/completion audit. An actual budget-save over300 is ineligible for the primary capped comparison; keep raw match sensitivity and flag it without an earlier fallback. If max1600 precedes the budget trigger, budget300 stays missing. Coincident-step slots remain distinct, including identical audio hashes.

The same A15 reserve/800 stop and deadline mechanics apply. Save initial, every100-update recovery, planned endpoints, and final recovery full state. Recovery artifacts are not scoring alternatives and do not resume generation. A partial or failed trajectory retains every verified committed endpoint; all other registered slots remain missing. Missing commits, actual-save overruns, failed/truncated decodes and missing scores remain visible and primary=false. No decoder or large-v3 query occurs during smoke, optimization, or endpoint loss evaluation. The two-step no-decode A15 smoke uses dev02/seed1, masked then CE, before formal work, with the same20s arm caps and .01s test budget trigger. Any smoke failure is retained and stops formal execution.

## Full seal before all80 score slots

Seal all four trajectories, all16 registered endpoint slots including missing/failure records, and all four clean controls (source/target for both pairs) before any decode. No generation follows that seal. Score each of the20 input slots on base/small/medium/large-v3: exactly80 planned scores,20 per model. No duplicate-wave query deduplication. Every available slot is decoded once; missing slots get explicit missing score rows. Clean controls retain pair-specific source/target and reference intent; endpoint scoring uses that endpoint's pair target. IDs include pair/seed/arm/endpoint/model to avoid cross-pair misjoins.

Scoring imports/reuses the exact A15 official WhisperProcessor frontend and greedy English transcribe decoder, beam1/no sampling/no timestamps/max128 new tokens. Keep unstripped raw text/token IDs, `[a-z0-9]+` word-sequence exact primary, raw exact sensitivity, WER/edit distance/reference metrics, audio hash/Linf/SNR, truncation, attempted-query accounting and load/query costs. Available inputs that fail during `generate()` still count attempted proxy/victim queries. No inference has occurred during preparation.

## CPU analysis and scientific limits

The main readout is the two within-pair masked-versus-CE comparisons at `budget300`, with actual completed-save time/steps and A15 eligibility. The prespecified step1600 comparison is a **matched-update diagnostic, explicitly not a same-cost comparison**. Steps612/842 are secondary update-progress diagnostics. Keep all16 endpoints and all80 scores; unavailable scores remain primary=false. Also report per-proxy observed hits and raw strings, clean controls, losses, gradient/preupdate-state and waveform/delta/Adam distances within each pair, and every cost/overrun. Saved gradients refer to the preceding preupdate delta, not the final waveform. Do not compare tensor distances between different-length pairs.

Two adaptive existing units with one trajectory/arm do not establish independent confirmation, population advantage, seed stability, repeated-run reliability or causal old-hardware effects. Earlier success/failure history motivates selection and is not counted as new A16 data. No significance interval or method superiority claim is registered. Snapshot/logging overhead differs from historical runs and is charged.

## Planned reservation, release and recovery

Plan one root-owned `A16-crosspair-update` stage reservation, maximum3600 GPU-associated seconds inclusive of process imports, verification, hardware gate, loading, smoke, formal work, failures, scoring and cleanup. Four800s trajectory allocations plus120s scoring and120s load/smoke/verification allowances total3440s, leaving160s contingency. These are planning allocations, not evidence of equal actual cost. If remaining stage time cannot admit another800s trajectory plus120s scoring reserve, retain all remaining slots missing. The external guard is `timeout --signal=TERM --kill-after=5s 3590s`, timed externally by `/usr/bin/time`. Root checks GPU3 availability and reservation immediately before launch; no hardware settings are changed.

Internal process cost and closed external wall cost use one unique `A16-crosspair-update/UTLSA-crosspair-update-diagnostic-v1/run-001` job ID. Reconcile their maximum, never add nested timings or double-charge one process. Observed overruns remain reported. Exact A15 CPU-only external-stop recovery preserves committed endpoints, seals the16+4→80 plan, retains torn-final score ledger bytes/anomaly records, and fills missing scores without any GPU call. Complete or middle ledger corruption remains an error. A later analysis reads completed records plus explicit missing slots, without dropping units.

CPU tests cover exact archive seed/source/target identity, unchanged update AST/imported function identity and narrowly routed trajectory/scoring AST, ABBA order, all slot pair/seed/reference mappings, actual CPU Adam/wave/RNG/commit writer, no overwrite, partial/setup failures, orphan commit handling, torn-final score recovery, attempted-query accounting, capped/truncated/missing eligibility, primary300 versus matched1600 analysis, and unique inclusive cost reconciliation. Input/code/preregistration/source diff/model-cache seals require one root and independent review before GPU release. `input_seal.json` records CPU preparation, not a release. There is no reservation or `root_review_release.json` in this draft.
