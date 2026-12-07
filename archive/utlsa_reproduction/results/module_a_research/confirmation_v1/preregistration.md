> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_v1/preregistration.md`；源文件SHA-256：`360c0c119077655945e171f709138e69bcfaac7f984078512e271f40e8355c9f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Confirmation v1 prospective protocol draft

**Status: UNFROZEN; no confirmation sample has been drawn, no confirmation model inference has occurred, and no GPU execution is released.** This protocol implements the root's method choice after the completed development work. Root and independent review must precede a separate exact-byte pre-draw freeze. The dated folder name and draft hashes are provenance records, not evidence that a prospective freeze has occurred.

## Question, methods and scope

The sole formal comparison is **masked UTLSA (`masked_utlsa`, implementation `masked_encoder`) minus decoder-target cross entropy (`decoder_ce`)**, on the same source–target pairs, seed 0, local Whisper base/small/medium surrogates, perturbation bound and candidate-time budget. The question is whether masked target-feature alignment achieves a finite-panel target-transcription success-rate advantage of at least **+10 percentage points** over direct decoder CE under these exact conditions. This is a mechanism comparison, not a test of superiority to the original external ZQ-Attack or to all pure-audio approaches. Full-frame encoder alignment already served as a development ablation and is not a confirmation arm.

`zq_inspired_adapt` is included as a **descriptive secondary arm**. Its identity remains `ZQ-inspired-local-v1`, a local adaptation with three CTC models and Whisper-small, absolute Linf constraint and locally calibrated coefficients. It is not author code or an author-faithful ZQ replica. Completed development showed weak target-text attainment on its own proxies. Report that limitation alongside proxy text, counts, WER, perturbation quality and cost; do not turn its weakness into a ranking claim against the paper's method. Keep the original calibrated **sigma=0.001** version; the sigma-zero development diagnostic is not selected for this protocol.

Keep **epsilon=0.025**. The matched epsilon=0.03 development check did not improve aggregate large-v3 exact success and reduced SNR. This decision uses completed development only; it does not respond to any output from the new panel. No coefficients, objectives, seeds, time limits or success thresholds change after the pre-draw freeze.

## Fixed inputs and target population

The input frame is the existing immutable **60-item curated synthetic panel**, with exact JSONL SHA-256:

`e9be111ee3d7d2981637b800fcc337d30364dc2f70a652e8086723021e63304e`

Its source/target WAV paths and hashes remain in `../confirmation_data_draft/pool60_manifest.jsonl`. The root input review (`../confirmation_pool_root_review.json`, status PASS for fixed-panel inputs only) read all 120 strings and verified all **261** inventory references. `identities.json` pins that review, full inventory, collision documentation, panel JSONL and code/configuration identities. Draft validation rechecks the 261 entries, without ASR, optimization, sample selection or content modification. The original WAVs, texts, voice assignment and original data files are never rewritten or copied into a revised panel.

Each of the 60 distinct `family_id` values is an item label for its paired scaffold. The panel shares **10 broader grammar clusters**; these are not 60 independent human-language families. The target population is these **fixed 60 items**, fixed frozen methods and primary seed. No human-speaker, voice-population, grammar-population or general ASR-system inference is claimed. eSpeak voice conditions are fixed synthetic conditions.

No item is excluded or replaced based on source ASR, target ASR, proxy attainment, waveform duration, target difficulty, loss, quality or success. Clean-control decodes are diagnostic outputs collected after candidate sealing; they do not create an inclusion rule. Unknown target tokens, impossible CTC alignment or a method's invalid candidate retain the selected item and unchanged target and follow the registered algorithm-failure rule.

## Prospective draw and auxiliary seed subset

After root/independent review, the root writes a new `FROZEN_BEFORE_DRAW` record binding all `REQUIRED_FREEZE_FILES` named by `plan_builder.py`, including this protocol, settings, templates, builder/tests, source/model/environment identities and CPU evidence. A separate root draw release must bind that exact freeze hash, explicitly authorize only the draw and explicitly withhold GPU execution. `pre_draw_freeze.template.json` and `root_draw_release.template.json` are inert templates. Neither draft validation nor synthetic fixtures may draw or reveal actual panel selections.

The later, single draw uses **Python 3.12**, with the pinned standard-library random implementation recorded in `environment.json`:

```python
rng = random.Random(20261127)
selected_ids_in_draw_order = rng.sample(sorted(all_60_ids), 48)
repeat_ids_in_draw_order = rng.sample(sorted(selected_ids_in_draw_order), 8)
```

The second call continues the **same RNG**, with no reseed. There is no voice/domain quota, rejection, stratification, replacement or redraw. Archive both draw-order lists, Python version, panel hash, pre-draw-freeze hash and root draw-release hash in `draw_record.json`. The frozen analysis and runner plans list IDs in sorted order for deterministic execution and identify their immutable family labels. Sorting the output lists does not alter the draw. A second real draw or overwrite is rejected.

Seed **0** is the primary algorithm seed. The eight selected repeat items receive algorithm seed **1** for **both main methods only**, masked and decoder CE. They add zero primary units; primary denominator remains **48**. Repeat reports are descriptive agreement/transition/missingness checks, not 56 independent observations, an extra significance test, or a replacement for numerical determinism.

## Inputs, code, model identity and runtime

`identities.json` records full source hashes and critical AST hashes for the unchanged archived math and execution entry points. The generic runner remains `../confirmation_runner_draft/{runner.py,workers.py}`. The fixed configurations are:

| Arm | Unchanged configuration | SHA-256 |
|---|---|---|
| masked UTLSA and decoder CE | `../dev_mechanism/v2/config.json` | `9e6c6703167093595e73862b0b956494f1086c45aff9509c1e76c0ff22f0a48d` |
| descriptive ZQ local adaptation | `../zq_adapter/pilot_scale/attempts/pilot-001/validated_config.json` | `94a605d99464c0f38f434203a7200a814e6511009290d74e1e5507d1c88a3901` |

The selected method name/version/implementation mappings are stored in `draft_settings.json` and the future plans. The ZQ version keeps alpha `0.00012858168142679838`, eta `0.5`, sigma `0.001`, c1 `1.0`, c2 `10.0`, init_scale `0.026739162753834696`, epsilon `0.025`, and maximum **10000 completed outer iterations**. Its validated configuration also binds the calibrated-config and pilot-seal hashes. No new calibration is performed.

Both Whisper methods retain epsilon `0.025`, Adam step size **0.0015**, loss scale **1000**, maximum **2500 updates**, gradient-boost rule, checkpoint interval, frontend and objective math from A10. They load the **full** conditional-generation Whisper base/small/medium models in the same harness. Their loading/memory cost is not described as an encoder-only deployment cost. A saved CPU uniform initial delta is shared only across Whisper arms for each pair/seed. ZQ retains its own target-based initialization, proxy/noise order and archived sequential-memory updates; it does not receive the Whisper delta. Each job returns the frozen algorithm's **single final candidate**; there is no restart, trajectory selection or output-based checkpoint choice.

`model_inventory.json` records every local model path and file SHA from the existing reviewed source seals, covering six distinct proxy models plus large-v3. Drafting does not hash large weights again; the unchanged worker/loaders verify the frozen files before real use, and those checks are charged. Original source/configuration/model identities are not replaced by derived input metadata. Derived new-pair tokens, sample/tensor hashes and CTC alignment live only in a new owned run. Checkpoints and outputs are written under the generic runner's owned `runs/confirmation-v1` directory, with original `PROJECT` and model paths preserved.

`environment.json` records the observed CPU Python/executable and library versions: Python 3.12.12, torch/torchaudio 2.6.0+cu124, Transformers 4.51.3, NumPy 2.5.2 and SoundFile 0.13.1. Runtime is local/offline, float32, SDPA, four torch CPU threads per worker, CUDA matmul TF32 false, cuDNN TF32 false and float32 matmul precision `highest`. The root must record actual device availability before GPU release; there is no automatic device substitution.

## Device assignment and order before sampling

The device map is defined on **all 60 IDs**, independent of which items are selected. Sort the full 60-ID frame lexically, number ranks from zero, then assign `cuda:(rank % 4)`. Primary and repeat for a given item use that same registered device. Methods within each pair/seed block use the same device. No worker overlaps another block on the same device.

Use a fixed left rotation of the base arm list, with the following exact UTF-8 bytes and integer rule:

```text
message = "confirmation-v1-method-order|{pair_id}|seed={seed}"
rotation = int.from_bytes(SHA256(message.encode("utf-8")).digest(), "big") % arm_count
seed 0 base list = [masked_utlsa, decoder_ce, zq_inspired_adapt]
seed 1 base list = [masked_utlsa, decoder_ce]
```

Rotate the list left by `rotation`. This rule depends only on the item and seed, not the selected sample or any output. It does not force balance across the eventual sample. Blocks are listed in sorted primary-ID order followed by sorted repeat-ID order; devices run their own queues concurrently. Changes between Whisper and ZQ load/unload different proxy sets and all such costs are retained.

## Budgets, time limits and complete generation seal

There are **48×3 + 8×2 = 160** candidate jobs: 144 primary and 16 auxiliary repeat jobs. Each method/pair/seed has a **300-second end-to-end candidate clock**. Actual target setup/encoding, initial state, optimization, checkpoints, final objective/selection under the archived final-only rule and final FLOAT WAV serialization fall inside that clock. Model import/hash verification/loading and backend switching are outside the 300-second method clock and inside charged worker time. Normal budget-reserve stopping with a final candidate within 300 seconds is a valid attempt. A returned candidate or failure actually above 300 seconds is ineligible; a hard-killed process without a final record follows infrastructure-missing rules.

Reserve **15.5 GPU hours = 55,800 GPU-associated seconds total** for this confirmation, including all loading, generation, scoring, failed work, kill/reap latency and teardown. Sum simultaneous subprocess costs; wall-clock concurrency does not reduce the charged total.

| Fixed allocation | Count | Seconds each | Total seconds |
|---|---:|---:|---:|
| Three-arm primary block | 48 | 980 | 47,040 |
| Two-arm repeat block | 8 | 660 | 5,280 |
| All scoring | 1 | 2,100 | 2,100 |
| **Allocated total** | | | **54,420** |
| **Task hard cap** | | | **55,800** |

Raw method clocks total **48,000 seconds = 13.333333 GPU hours**. Allocations total **15.116667 GPU hours**, leaving **1,380 seconds** below the hard cap. A 2,100-second scoring reserve must remain protected before launching any new generation block. Fixed loading timeout is **60 seconds**, per-decode timeout **30 seconds**, and scoring total timeout **2100 seconds** on `cuda:0`. Actual costs, not these reserves, are charged. Budgets are ceilings, not permission to add restarts or spend spare time selecting candidates. Failure of an allocation or resource cap never triggers an automatic new budget.

Every selected primary and repeat job has a registered status, including jobs that never launch. Atomic checkpoints preserve partial state for audit; no automatic continuation/retry is registered. Parent watchdogs kill timed-out subprocess groups, account through process exit/reaping, and retain missing statuses. The root may later inspect an incomplete attempt, but a new run or retry is not silently folded into this protocol.

**All 160 planned statuses and every final or orphan WAV must be sealed before any victim or proxy decode.** No victim calls, proxy decodes or success-feedback candidate choice occur during generation. The complete status/WAV seal must verify again before scoring. A changed plan, source, model, status or WAV fails verification rather than creating a replacement output.

## Scoring, controls and denominators

Use the exact existing word-exact endpoint: lowercase and tokenize with `[a-z0-9]+`, then compare complete ordered word sequences. Raw text exact, edit distance/WER and token IDs are audit/sensitivity outputs. They do not replace the primary endpoint based on more favorable results. The victim is frozen local large-v3, absent from generation gradients/optimization.

Use each model's own official local processor; Whisper uses English, transcribe, greedy single-beam, no sampling, no timestamps and `max_new_tokens=128`. Retain generated IDs, raw-logit and processed-score argmax IDs, text and truncation flags. CTC retains frame argmax, collapsed token IDs and blank ID; merge adjacent duplicates before removing blank, preserving blank-separated repeated labels. Retain Linf, SNR, CPU/GPU/query timing, loader times and errors.

`method_proxies` requests large-v3 plus the method's actual proxies: four requests for each masked/CE candidate and five for each ZQ candidate. Score source and target clean controls for every selected primary pair on all **seven models** (six distinct proxy union plus large-v3). Repeat items share the same clean controls; no extra repeat-control queries are created. Clean ASR recognition and proxy attainment are reported for all requests, including failures, without filtering or adjusting target strings.

| Requests | Calculation | Denominator |
|---|---|---:|
| Primary candidates | 48×(4 masked + 4 CE + 5 ZQ) | 624 |
| Repeat candidates | 8×(4 masked + 4 CE) | 64 |
| Source/target controls on all seven models | 48×2×7 | 672 |
| **All planned decodes** | | **1360** |

This includes **256 victim requests** and **1104 proxy requests**. Candidate success analysis includes exactly the registered method/ID/seed cells even if no WAV is available. The rich scoring ledger retains **every one of 1360 declared requests**; missing candidate, loader/query/process error or exhausted scoring cap is an explicit row. A missing decode is not silently counted as an observed transcript or removed from its denominator.

## Eligibility, failures and registered analysis

The compact outcome contract remains the reviewed analyzer's exact eight fields: `id`, `family_id`, `method`, `seed`, `observed_exact`, `eligible`, `status`, `missing_reason`. A sealed envelope binds the exact analysis-manifest bytes. The frozen manifest maps `utlsa_method="masked_utlsa"`, `baseline_method="decoder_ce"`, `secondary_methods=["zq_inspired_adapt"]`, `primary_seed=0`, sample M=60/n=48, alpha=.05 and threshold=.10. Field names inherited from the analyzer do not change the scientific comparison. No analyzer redesign is made.

* `completed`: a within-budget valid final WAV and complete victim score; boolean eligibility and observed word-exact, null reason.
* `algorithm_failure`: known nonfinite/invalid objective or candidate, invalid fixed target token/alignment, or actual returned generation time above 300 seconds; eligible false, observed exact boolean/null, null missing reason. This is a known zero and retains the primary denominator.
* `infrastructure_missing`: unresolved loading/OOM/device/process loss, parent hard timeout without a trustworthy final outcome, jobs not launched for budget, or missing victim scoring. Both flags null and a nonempty reason. Preserve the unknown potential outcome, not an observed failure. A known algorithm failure remains a known zero even if its diagnostic victim score is missing.

No automatic retries or output-dependent replacements are permitted. All spent time is included. Report full denominators, every reason, failures and missingness, known-result counts, full-denominator bookkeeping, and the reviewed worst/best feasible-completion envelope. Failure-as-zero bookkeeping alone cannot establish or rule out +10 percentage points in the presence of unresolved infrastructure outcomes.

Only the **masked-minus-CE** primary comparison receives the reviewed finite-population **at-least-95%** paired interval. Let b be sample masked-only success and c be sample CE-only success. For a category population count K, X follows Hypergeom(M=60,K,n=48) under the registered SRS. With a=.05/4=.0125, invert each category's two tails exactly using the unchanged analyzer:

```text
L(x) = min K with P_K(X >= x) >= a
U(x) = max K with P_K(X <= x) >= a
CI = [(L(b)-U(c))/60, (U(b)-L(c))/60]
```

The four-tail Bonferroni guarantee does not require independence of b/c or IID utterances. The point estimate is `(b-c)/48` when all outcomes are known. With missing infrastructure outcomes, use the analyzer's dynamic-programming set of every feasible paired completion and the envelope of their intervals; report bounds and attaining discordant counts. This formal guarantee is conditional on genuinely frozen item/method/seed potential outcomes and a valid SRS. Runtime/GPU nondeterminism and resource contention may undermine fixed potential outcomes even with fixed seeds; state this limitation explicitly. The repeat subset documents one aspect of stability and does not repair it.

Registered threshold rules are unchanged: **supported** if the worst-case interval lower bound is at least +.10; **not_supported_at_threshold** if the best-case upper bound is strictly below +.10; otherwise **insufficient_evidence** (including equality at the upper threshold). Report the exact interval and scope with the judgment. Do not substitute a population/human/general-method claim. ZQ receives descriptive counts, paired counts, WER, quality, cost, clean-target/proxy-text attainment and missingness only; no additional confidence interval, threshold decision, joint confirmatory claim or unregistered multiplicity argument. Repeat stability is descriptive only.

## CPU checks and next review steps

`test_plan_builder.py` samples **synthetic `fixture-*` IDs only**. It checks 48/8 dimensions, same-RNG continuation, sample-independent full-frame device/order mapping, 160-cell/1360-query design, method/version/config identity, generic runner/analyzer compatibility on synthetic ledgers, and rejection of an unfrozen or unauthorized draw. `validate-draft` checks only identities and unselected templates. Neither command runs real-panel Random.sample, tokenization/encoding, ASR or GPU work. The known `dev-00` operational smoke is separate development evidence that actual entry points/scoring mechanics work, not confirmation data.

After review, a later root-created exact-byte freeze may authorize the single draw; after draw verification a **separate root review release and device/budget gate** must authorize any execution through the unchanged runner. No such freeze, draw release, candidate generation or scoring output exists in this draft delivery. Any material protocol change before those steps requires new exact hashes and review; any change after outcomes must be disclosed and cannot be called prospective under this registration.
