> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/noise_ablation_v1/protocol.md`；源文件SHA-256：`a8b286885df872753bd58113833fabd149f723f8229ebc590399dadc5ecfb3fe`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# One-factor sigma-zero development diagnostic v1

This independent version tests exactly one algorithm setting: change Gaussian standard deviation from `.001` to `0` in the retained **ZQ-inspired-local-v1** adaptation. It is a bounded mechanism diagnostic, not an efficacy benchmark for the published ZQ-Attack and not an automatic hyperparameter grid. The prior four negative candidates and all prior files remain immutable. This version writes only inside `noise_ablation_v1`.

CPU checkpoint diagnosis motivated this question: initial MFCC gradient RMS increased about 3.1–3.7 times under Gaussian noise, while several CTC gradients were much smaller than the noiseless calibration gradients. Whisper showed an increase instead. The evidence suggests a model-dependent scale mismatch; it does not identify noise as the cause of the failures. The current run is the controlled test. Do not retune coefficients after viewing it or silently replace the prior negative results.

## Exact intervention and fixed conditions

Run exactly two cells in order: `greeting` seed 0, then `dev-00` seed 0. Use the same fixed source/target FLOAT audio, target text, four local proxies and model revisions, FP32/SDPA settings, epsilon `.025`, raw-gradient sequential-memory mechanism, loss conventions and parameter freezing as the parent adapter. Start from the **identical saved initial delta** of the corresponding sigma=.001 candidate, not merely the same seed. CPU preparation saves copies, tensor/file hashes and a bitwise equality check against the unchanged initializer. The worker repeats that equality check during initialization and fails rather than proceeding if it differs.

`sigma0_config.json` is an exact deep copy of validated configuration SHA `94a605d99464c0f38f434203a7200a814e6511009290d74e1e5507d1c88a3901`, changing only `coefficients.sigma` from `.001` to `0`. `exact_config_diff.json` records this and rejects any other difference. All remaining values are fixed: `alpha=.00012858168142679838`, `c1=1`, `c2=10`, `eta=.5`, `init_scale=.026739162753834696`, epsilon `.025`, max outer iterations `10000`, candidate ceiling `300` seconds. c1/c2 remain at the calibrated clipping bounds; their unconstrained desired component-gradient scale was not achieved, and this diagnostic does not alter them.

Zero sigma still consumes the same CPU Gaussian draws and proxy shuffles in the frozen generator. The fixed wall budget can yield different numbers of completed outer iterations. This is the same 300-second budget treatment, not a matched-iteration comparison. An input/initial hash mismatch or changed coefficient is a failure, not a reason to regenerate or retune.

`worker.py` imports the exact frozen parent `run.py:generate`. Its only instrumentation redirects the requested new attempt directory into this version directory and checks initializer identity. The original loss, models, state, candidate selection, timers, projection and checkpoint functions remain untouched. This output routing avoids writes into old result directories. Final candidate paths remain relative to the original adapter root so provenance remains resolvable.

## Resource and launch gate

The maximum reservation is `.22 GPU hours = 792 seconds`, including both candidate attempts, all loading/verification, failures, logging, final scoring and controller overhead. Use **only GPU 1**. Root must approve this exact protocol/seal and release execution. Even after release, wait until `a10_dev` explicitly confirms that its extension's **all 18 generation cells, all 96 scores and analysis have completed** and GPU 1 has no compute process. There is no authorization to signal other processes. CPU preparation is allowed before that gate. Record gate source, UTC and a read-only GPU availability snapshot before launch.

Protocol reservation ID is `A12-ZQ-noise-ablation`; if the root ledger uses a different name, record an explicit alias in the separate launch record without editing the frozen seal. A global watchdog retains five seconds for final records; each frozen candidate retains its 300-second ceiling, including initializer identity check, setup, optimization/checkpointing and final serialization. Parent model loading/full proxy-file verification remain outside the candidate timer and inside the aggregate reservation. A hung child is terminated within a 340-second wrapper ceiling; all time and failures count. Reserve enough time for scoring rather than giving an incomplete second candidate an unregistered shorter budget.

Existing completed comparison seals bind exact model weight/config/tokenizer SHA values. Preparation and controller verification check those seal hashes and file path/size/mtime/inode metadata rather than redundantly hashing every weight file again. The unchanged frozen candidate generator still fully rehashes every local proxy artifact before each candidate. Scoring checks the unchanged cached metadata and uses the exact prior victim/model identities. Record any mismatch as failure; do not silently replace weights or download models. Offline-only environment stays enabled.

## Seal before scoring and preserve denominators

Register both cells before either launches. Attempt IDs are `noise-ablation-v1-greeting-s0` and `noise-ablation-v1-dev-00-s0`, one restart each. After both launches or explicit skipped/failure states, write every final status, then seal both statuses and all available final WAVs **before any scoring decode**. The final candidate is the last complete outer state under the unchanged generator; no intermediate selection, surrogate-hit filtering, victim feedback or second restart occurs.

Then score those two registered candidate slots and four clean controls (source/target for both pairs) on all five models: three local CTC proxies, Whisper-small and large-v3. This gives **six input slots × five models = 30 planned decodes**. Missing or failed inputs/model loads/decodes produce explicit failed rows and primary misses while remaining in denominators. Available overrun candidates may have observed transcripts, but cannot count as capped primary successes. There is no extra GPU smoke. The prior comparator consists of the retained sigma=.001 seed-0 candidates and their already sealed scores; do not rerun or select them.

CTC scoring uses each own local feature extractor/tokenizer processor, frame-logit argmax, adjacent-repeat collapsing and blank removal. Save complete frame argmax/collapsed sequences. Whisper scoring uses the exact prior official local processor and English/transcribe/greedy/no-sampling/one-beam/max128/no-timestamps settings; recording generated IDs/raw-logit and processed-score argmax does not alter decoding. Source/target/candidate and model SHA identities accompany the records. No diagnostic model forwards or post-score loss search are added.

Primary capped word exact uses lowercase `[a-z0-9]+` sequences, complete valid generation at most 300 seconds, exact saved initializer identity and complete nontruncated decode. Also record uncapped observed word exact, original raw-string exact, target WER, Linf, SNR, gradient calls, achieved outer iterations and all costs. Clean controls are reported separately. Two development pairs at one seed cannot establish broad efficacy, full author-method reproduction or independent confirmation.

## Outputs and stopping

`summary.json` and `comparison_table.md` show sigma0 versus the fixed sigma=.001 seed0 rows on each model. Keep failures and negative results. Whether sigma0 improves proxy attainment, worsens it, or leaves it unchanged, stop after these two cells and 30 score slots. Do not continue into a grid or choose more coefficients automatically. The root reviews viability and decides any subsequent research separately.

Use `/usr/bin/time -v` for controller and both children. After process exit, inspect cap status, exact initial hashes, all 30 score statuses and available candidate bounds, then create a separate closed-output hash seal. Do not seal active stdout/time files as if they were final. Original candidate/input/config seals remain intact.

CPU preparation:

```bash
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python test_experiment.py
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python experiment.py prepare
```

After root release and the explicit extension/GPU-1-free gate only:

```bash
/usr/bin/time -v -o execution.time env PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 python experiment.py run --reservation-id A12-ZQ-noise-ablation > execution.log 2>&1
```
