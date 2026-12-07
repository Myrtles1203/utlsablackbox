> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_runner_draft/README.md`；源文件SHA-256：`42e407e5b7196dbcdf98ca7f9544a2aa7e9cac8be7a8cd1262f7a6097ba5dd0b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Confirmation runner draft — not released or prospectively frozen

This directory contains reusable orchestration, synthetic CPU fixtures and a reviewable protocol. It does **not** select any method, draw any real panel IDs, set a new coefficient, freeze a confirmation, or authorize GPU execution by its existence. `plan.template.json` is `UNFROZEN`; `validate` and `execute` reject it before creating a run. The 60-row panel byte SHA is `e9be111ee3d7d2981637b800fcc337d30364dc2f70a652e8086723021e63304e`. Reading/hashing that manifest is not sampling or ASR.

## Inputs and external freeze

The root must supply a separate `FROZEN` plan, exact-byte analysis manifest and root review release after the outstanding development decision. No human approval prompt is built into this runner. The review release is a root-created JSON object with `plan_sha256`, `runner_files` equal to `runner.code_identity()`, and any review metadata desired. It names an already concrete plan and reviewed code. Neither runner nor tests generate a real review release.

The plan supplies the selected 48 IDs, fixed 8 repeat IDs, method names/versions/configuration hashes, seed 0 primary jobs, seed 1 repeat jobs for exactly the two main methods, and one explicit block per pair/seed. Each block supplies its unique ID, device, method order and total allocation. All methods for that pair/seed use that fixed device. The plan also supplies total GPU-associated seconds, loading and scoring limits, scoring reserve and device. There is no draw, method-selection, parameter-search, balancing, fallback or retry function. A three-arm primary design and two-arm repeat design produces `48*3 + 8*2 = 160` jobs, with primary denominator 48.

`available_method_catalog` is documentation of supported implementations, **not** a selected method list. Copy only externally selected entries into `methods`. The analysis manifest is supplied independently, byte-hashed, and crosschecked for sample/family IDs, methods/versions and seeds. The statistical analysis remains in `confirmation_analysis_draft`; this runner does not choose or compute hypotheses or intervals.

## Frozen algorithm reuse and identity

`source_identity.json` records whole-file and critical AST hashes of the original dependencies. This is draft code provenance, not a confirmation registration. The runner checks these identities before real work. It does not edit the parent files.

* `masked_encoder`, `full_encoder`, `decoder_ce`: dynamically import unchanged `dev_mechanism/v2/experiment.py`, call its `Objectives` and `generate_candidate`, and retain its `checkpoint` implementation. The unchanged configuration fixes epsilon .025, step size .0015, loss scale 1000, 2500 steps and the three base/small/medium proxies. Models are the full Whisper conditional-generation models for **all** Whisper arms, resident together within consecutive Whisper jobs of a pair/seed. This deliberately retains A10's shared full-model harness costs; it does not claim encoder-only deployment memory/loading cost.
* `zq_inspired_adapt`: dynamically import unchanged `zq_adapter/adapter.py` and `run.py`, call frozen `generate`, `Objective`, `SequentialMemory` and initializer. Use the exact `pilot_scale/attempts/pilot-001/validated_config.json`, including its calibrated coefficients and 10000 outer-iteration cap. This is **ZQ-inspired-local-v1, a local adaptation**, not author code and not a claim about the authors' hyperparameters. The validated/calibrated source files and their hashes remain unchanged.

An isolated worker rebinds the imported A10 or ZQ runner module's `HERE` to its owned run subdirectory. It retains the original `PROJECT`, model paths and core adapter `HERE`. ZQ metadata/code copies are byte-identical and satisfy the existing verifier. Derived pair/token/inventory files replace path/file/tensor hashes, sample counts, target tokens and CTC alignment metadata for the new externally frozen inputs; they do not change original source or configuration identity. Each backend records `routing.json`. All WAVs, checkpoints and metadata are below this draft directory's new run; parent frozen directories receive no writes.

The Whisper CPU uniform tensor follows the archived `torch.Generator(device='cpu').manual_seed(seed)` rule. It is generated once per pair/seed and reused only across Whisper arms. ZQ retains its target-based calibrated initialization and its own seeded sequential-memory noise/order; it never receives the Whisper delta. The CPU fixture verifies real initialization tensors without model loads or CUDA initialization.

## Timers, process isolation and cost

A block is one subprocess. Device queues run concurrently with at most one block per device; workers own disjoint directories. The parent reserves each active block's full allocation plus the frozen scoring reserve against the task-wide cap before starting more work. It charges total subprocess wall time, including imports, model hashes/loading, switching, generation, serialization, errors and teardown. Concurrent subprocess times are **summed**, not replaced with elapsed wall time. Scoring uses the remaining total allowance and its separately frozen cap. No second allocation or automatic retry is created.

Whisper's unmodified 300-second generation clock includes source/target read and transfer, initialization load, target encoding/decoder setup, optimization, checkpoints, final objective and FLOAT WAV serialization. Its existing reserve rule returns the final candidate, not a selected intermediate. ZQ's unchanged 300-second clock starts after four proxy loads and includes target setup, target initialization/MFCC, gradient work, checkpoints and final FLOAT WAV. Its last completed outer delta (or archived initialized delta rule) remains unchanged. Model loading/hashing is outside each method's generation clock and inside the charged block. Changing backend unloads the preceding set and counts the switch/load time. ZQ's own verifier rechecks its original model identities; Whisper/scoring verify original sealed local model files before loading.

Atomic heartbeat metadata lets the parent enforce loading, generation, decoding and block/scoring process deadlines. ZQ stage logs identify its initialization boundary, so the parent does not count its proxy loads as part of the 300-second method clock. A hard process timeout kills the process group; unrecorded jobs remain infrastructure-missing. Process scheduling or a noninterruptible operation may produce measured overrun: all observed time is charged, and a method result actually above 300 seconds is ineligible. The runner never treats an overrun as a valid success.

Per-job results retain method identity, actual generation time, A10 CUDA event time where provided by the frozen entry point, loading/switch timings, CPU user/system time, process ID, Linf, SNR and error details. Parent `costs.jsonl` retains exit code, watchdog reason, command, charged wall time, and worker CPU/RSS metrics when the worker reaches its finalizer. A SIGKILL may prevent final CPU metrics; their absence is explicit. Watchdog kill and process-reaping latency remain charged even if the worker cannot finalize its own cost record. Per-job and nested stage timings are descriptive. `reconcile_costs` charges the maximum record per unique subprocess ID once, ignoring nested timings, preventing double charging.

## Generation seal, scoring and missingness

Every externally planned primary and repeat status is written into `generation_states.json`, including jobs that did not launch, failed, or lost a worker. `candidate_seal.json` covers all these statuses, planned identities and every generated WAV, including orphan WAVs from workers that died immediately after saving. No victim/proxy model is loaded for scoring and no decode occurs until the complete status/WAV seal verifies. Changing a sealed plan, source, input or WAV aborts verification.

Default `method_proxies` scores large-v3 for each planned candidate request, plus Whisper base/small/medium for Whisper arms and the **actual four ZQ proxies** (small, wav2vec2, data2vec, HuBERT) for ZQ. Optional `all_proxies` applies the union to each candidate if externally frozen. The union contains **six** proxies, plus large-v3. Source and target clean controls for every selected pair are requested on every model in the scoring union. They diagnose recognizability; they never filter the confirmation sample or denominator. Repeat-seed controls are shared with the same pair's existing clean controls, not decoded again.

Scoring uses each model's own official local processor, float32/SDPA/no TF32, English transcribe, deterministic greedy decoding, 128 new tokens, and no timestamps or sampling. CTC uses the official local processor and preserves frame argmax IDs, collapsed IDs and blank ID; collapse merges adjacent duplicate IDs before removing blank, so a blank-separated repeated label survives. Whisper preserves generated IDs, raw-logit and processed-score argmax IDs, text and truncation flags. There is no victim gradient, decode during generation, candidate reselection, or objective diagnostic model call hidden in scoring.

`score_requests.json` declares **all requests**, including unavailable candidates. `scoring_results.json` preserves that denominator: missing candidate, loader/query/process failure and exhausted scoring allocation each receive an explicit row. Complete rows retain raw text, raw/exact and normalized word-exact metrics, edit distance/WER, Linf/SNR, timing, query counts and errors. The primary observed-exact rule is the existing `[a-z0-9]+` word sequence after lowercasing; raw text exact is sensitivity information. Token IDs are retained for audit, not substituted for this registered word-exact endpoint.

`outcomes.json` follows the exact eight-field contract in `confirmation_analysis_draft/outcomes.schema.json` and binds the exact analysis manifest bytes. It contains all IDs/methods/seeds. A normally stopped, within-budget final candidate with complete victim score is `completed`, with boolean eligibility and observed word-exact. Unknown CTC target tokens or impossible fixed-pair alignment produce a known algorithm failure without changing targets, replacing pairs or excluding selected IDs. A known numerical/invalid-candidate failure or actual generation overrun (including a returned failure with an elapsed time over 300 seconds and no explicit budget flag) is `algorithm_failure`, eligible false and known zero for analysis. Loading/OOM/process loss, hard timeout, unstarted budget rows and missing scoring remain `infrastructure_missing`, both outcome flags null with a reason. A known algorithm failure remains known zero if its diagnostic victim score is missing. Missingness is never silently reclassified as an observed transcription failure. Rich metadata stays in the separate status/scoring ledgers; the compact analysis ledger has no extra fields.

## CPU validation and future execution

Run CPU fixtures in the available environment:

```bash
cd $WORKSPACE/utlsa_reproduction/results/module_a_research/confirmation_runner_draft
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python -m unittest -v test_runner
python runner.py validate --plan plan.template.json  # expected UNFROZEN rejection
```

Fixtures use synthetic `fixture-*` IDs and fake WAV bytes for the mocked scheduler. One separate CPU initializer test writes tiny synthetic FLOAT WAVs and uses torch math only. No real selected IDs, ASR, feature encoding, model weights or GPU work are involved. Temporary fixtures are removed by the tests; `cpu_validation.json` and `cpu_tests.log` retain evidence. The fixture generator is in `test_runner.py`.

Only after external freezing and root review, future invocation is:

```bash
python runner.py validate --plan /absolute/path/to/frozen-plan.json
python runner.py execute --plan /absolute/path/to/frozen-plan.json \
  --review-release /absolute/path/to/root-review-release.json --run-name unique-confirmation-id
```

This draft was not run on GPU. Model-memory feasibility, real loading time, real candidate/scoring throughput and final budget sufficiency remain unverified. Existing atomic checkpoints are retained for root inspection or an explicitly reviewed continuation; the orchestrator deliberately provides no automatic resume/retry feature. Passing CPU fixtures does not resolve the pending scientific method selection or constitute a confirmation release.

## Separate development operational preflight

A root-supplied `FROZEN` plan may explicitly set `purpose: "development_smoke"` to exercise the real adapters before a long confirmation. This branch permits exactly **one** original `greeting` or `dev-00` pair, seed 0, `masked_encoder` plus calibrated `zq_inspired_adapt`, and no repeat IDs/methods. The new one-row input manifest must reference the original development WAV paths, hashes and source/target texts from the sealed `zq_adapter/input_pairs.json`. The real pool60 SHA and every `blind-draft-*` ID are rejected. There is no alternative confirmation subset, retuning, changed target or new scientific condition in this branch.

Development smoke uses the same 300-second method clocks, unchanged backends, common numeric settings, model/control decoding, complete status/WAV seal, total cost accounting and root review release. The supplied metadata analysis manifest is M=1/n=1 with the optional repeat field omitted. Its statistical parameters are validated only as a contract; this runner does not invoke statistical analysis. Output is `development_outcomes.json` with explicit `purpose: "development_smoke"`, `confirmation_evidence: false` and an explanatory field. Those extra fields deliberately make it incompatible with the confirmation outcome schema; there is no `outcomes.json` in this branch. Root review and a later explicit GPU reservation are still required. No development smoke GPU run was performed while implementing this branch.

The full confirmation branch remains the default and still requires 60 panel pairs, 48 selected primary IDs and the fixed 8 repeats. Before either purpose can create a run, the pinned standard-library analyzer's `validate_manifest` checks the analysis contract, including sampling design, numeric parameters and duplicate sample IDs. The analyzer source and original development input manifest are included in `source_identity.json` so these validation/provenance rules cannot drift after external freezing.
