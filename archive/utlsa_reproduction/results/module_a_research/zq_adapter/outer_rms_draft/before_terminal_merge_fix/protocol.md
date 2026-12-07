> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/outer_rms_draft/before_terminal_merge_fix/protocol.md`；源文件SHA-256：`b8ef4d5f434e4630342d52965a1bdd9a98273ee45de7a5167a1f0444c53bbcd5`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Prospective outer-RMS optimization diagnostic — unfrozen draft

This package prepares a possible local offline ASR optimization experiment. It is **not frozen, registered, reserved or released for GPU execution**. No model inference, candidate audio generation, coefficient change or GPU work was performed during preparation. Existing sigma-zero artifacts are used read-only. A15 results and root selection precede any execution decision.

The method name is **ZQ-inspired-local-v1, outer-RMS diagnostic**. It is not a faithful reproduction of the published ZQ attack. The original NeMo proxies, author coefficients and initialization search remain unavailable in this local adaptation. The historical sigma-zero run remains intact.

The question is whether fixing the effective outer waveform-step RMS improves proxy optimization when the archived trajectories exhibit late steps roughly 50–64 times below the original pilot's intended post-eta scale. That observation motivates this prospective experiment; it does not establish that step shrinkage caused failed target attainment.

## One change

Keep the verified sigma-zero inner loop exactly: shuffle four proxies per outer iteration, start history at detached `d0`, and for proxy j average its input gradients over detached `d0..d(j-1)` using the same proxy-local Gaussian draw (sigma remains zero). Form each `dj = project(d0 - alpha*average_gradient_j)`. The source, text/CTC losses and their reductions, relative/MFCC penalties, coefficients, frontend, gradient precision, projection, initialization and ensemble arithmetic mean remain unchanged.

At outer completion compute

```
mean = mean(d1, d2, d3, d4)
u = eta * (mean - d0)
delta_next = project(d0 + rho * u / RMS(u))
rho = 0.00125
```

Rho is the fixed **post-eta** waveform RMS, obtained from the original pilot's intended .0025 pre-eta RMS and eta=.5. Eta is not multiplied a second time after normalization. This is one scalar rescaling of the effective ensemble direction after the original projected inner steps. It does not normalize individual proxies or reconstruct a raw gradient from clipped states. Before final projection it preserves the effective direction at the same starting state. Final projection may shorten or rotate the step, and future trajectories, inner clipping and proxy gradients can differ. This distinction prevents a claim that all realized updates have RMS rho or that trajectories share gradients after their first divergence.

Reject a nonfinite source, history mean, direction, RMS or normalized step. Reject RMS <= 1e-12, including zero; mark that candidate failed with no fallback, restart, skipped iteration or coefficient change. Common projection enforces absolute Linf <= .025 and audio in [-1,1]. Save the variant and rho in checkpoints, rejecting a historical checkpoint with no matching variant. Keep the original per-gradient checkpoint/RNG/history mechanism and final-only candidate rule. Extra outer diagnostics record raw u RMS, preprojection and realized step RMS, projected-coordinate fraction and u tensor SHA; their time counts toward the same budget.

`advance.diff` gives the exact original/new `advance()` source difference. The method differs only in its final outer-update block. `outer_update.py` separately supplies the new scalar operation and checkpoint identity guard; `worker.py` reuses frozen `run.py` and redirects outputs into this directory. No archived source file is edited. `exact_config_diff.json` shows one added outer-update specification; every existing sigma-zero config key is identical.

## Fixed inputs and accounting

Run, if later selected, exactly greeting seed0 then dev-00 seed0. Sources, targets, text and four proxy snapshots match `noise_ablation_v1`. Use its exact saved initial tensors (`draft_plan.json` records byte and tensor hashes); the worker verifies its unchanged initializer produces those tensors bitwise. Do not select or revise inputs from victim outcomes. Rho is fixed before any new candidate or score.

Use alpha=.00012858168142679838, eta=.5, sigma=0, c1=1, c2=10, init_scale=.026739162753834696, epsilon=.025 and max_outer_iterations=10000. These are local coefficients, not author parameters. The earlier calibration's c1/c2 clipping means it did not attain the intended unconstrained gradient ratios; this experiment does not repair or claim those ratios.

Each candidate retains the runner's 300-second wall ceiling including initialization, objective construction, optimization, all checkpoints and candidate serialization. Proxy loading/inventory verification is outside that candidate clock, but inside the prospective **792-second single-device allocation** along with process startup, failures, all scoring and controller analysis. No device or reservation is assigned in the draft. A future root release must bind this exact review snapshot, an assigned CUDA device and a reservation; it cannot be inferred from this protocol. The controller uses two sequential child processes, external `/usr/bin/time -v` logs, a 340-second child limit and an internal watchdog. A resource overrun invalidates all primary hits and remains charged.

`launch.py` supplies the external terminating guard. It permits at most **760 seconds for the workload**, then sends TERM to its recorded controller and child process groups, permits **3 seconds TERM grace**, sends KILL to remaining owned groups and permits **3 seconds cleanup**. The controller and each child lead separate sessions; PID, group and process start ticks are recorded and checked before signaling. The GNU time monitor remains outside the `setsid` workload group, so its closed `execution.time` survives workload termination. After that guard closes, a fresh, standard-library-only CPU process runs `recovery.py` for at most **20 seconds**. These intervals total 786 seconds, leaving **6 seconds** for launch/final bookkeeping, including the monitor's short final wait. The launcher records any surviving owned groups and any recovery failure. No process belonging to another job is signaled. No elapsed-time promise is inferred from `/usr/bin/time` alone.

Cost is written in the controller's finally block before recovery and again in its own final closure; the external launcher also writes cost in finally. `recovery.py` parses closed `execution.time`, optional closed `launch.time`, both child `.time` files and internal/external JSON clocks. The single-job charge is their conservative **maximum**, with the sequential child-time sum used only as a lower bound; parent and nested phases are not added twice. A final external guard/job clock replaces a smaller internal timestamp. Missing or malformed time evidence is recorded rather than silently interpreted as zero. A resource overrun or unclosed owned group invalidates primary credit. The cost record distinguishes provisional internal closure from final external reconciliation.

Register both candidate slots before either starts. Missing, failed, interrupted, nonfinite and over-budget attempts remain in the denominator of two for every proxy. Seal both terminal states and every available final FLOAT WAV before any scoring. Never decode during optimization or choose a checkpoint by ASR output. Return only the last completed outer delta, or the frozen initializer if no outer step completed. A degenerate-direction failure is not eligible even if a partial candidate file exists. No rerun is automatic.

Interrupted score recovery preserves the entire original JSONL byte stream under a SHA-named backup, records the reason and raw discarded suffix in `transcripts_recovery.json`, and retains preceding valid rows. Only an invalid **unterminated final line** is treated as a torn append. Corruption in a terminated or nonfinal line, an unknown slot or a duplicate slot is rejected as a fatal ledger failure. The valid prefix remains evidence, all primary credit is invalidated, all missing slots are filled, and cost is still charged. CPU recovery reads committed candidate records, writes two authoritative `terminal_generation_states.json` rows, seals every available WAV if needed, and closes all 24 score slots without loading models or producing audio. It never performs a replacement decode or candidate attempt.

## Proxy-only final scoring and comparison

Plan **24 score slots**: two final candidates plus the same four clean source/target controls, each on wav2vec2-base-960h, data2vec-audio-base-960h, hubert-large-ls960-ft and Whisper-small. **No large-v3 model load or query is planned.** Missing candidates or decode failures retain their score slots and count as failed target attainment. Clean controls are repeated and their full cost is included, rather than reusing historical transcripts without cost.

Use the historical greedy CTC argmax/collapse and each own frozen processor. Whisper-small uses English transcription, no timestamps, greedy one beam, maximum 128 new tokens, and logs actual generated token IDs plus raw/processed argmax IDs. Record model file SHA from the existing sealed inventory, audio byte/tensor SHA, decoding status/time, normalized word exact, raw exact, observed WER, generation Linf/SNR, iteration counts and gradient calls. A truncated decode cannot be a primary hit. Cached model paths, resolved targets, sizes, inode and mtime are checked against the archived metadata; preparation does not hash all weights again. The frozen generator still performs its original full inventory verification before a future candidate.

Compare only against the retained **sigma=0** seed0 cells in `noise_ablation_v1`, not the earlier sigma=.001 cells. Report per-pair transcripts and target metrics, each proxy's hits out of two, all-four-proxy attainment, realized outer-step/projection measurements, wall costs, failed attempts, gradient calls and achieved outer iterations. Device, workload timing and update counts may differ under the fixed 300-second ceiling. This is a small historical optimization comparison with two development pairs, not a randomized causal estimate, a victim transfer evaluation, a new freeze decision, or evidence of advantage over the author's ZQ method. Fixed-step normalization can amplify cancellation/noise or induce oscillation; report a negative outcome without an automatic grid or additional tuning.

## CPU preparation and future commands

Run the preparation and tests with the existing local Python environment and bytecode disabled:

```
PYTHONDONTWRITEBYTECODE=1 python -B prepare.py prepare
PYTHONDONTWRITEBYTECODE=1 python -B -m unittest -v test_outer_update test_recovery
PYTHONDONTWRITEBYTECODE=1 python -B prepare.py snapshot
```

The CPU suite covers analytic preprojection direction/RMS, projection bounds, zero/tiny/nonfinite rejection, original inner history/order/noise/gradients at a common starting state, partial-iteration resume, exact archived initials/config, unchanged frozen code, execution refusal without release, and a mocked actual controller retaining two failures and all 24 score slots. Recovery fixtures preserve a torn final row, reject middle corruption while charging, reconcile unequal internal/external clocks with a cap violation, and actually terminate a short synthetic CPU controller/child pair before invoking the fresh CPU-only recovery entry point. No pretrained model or audio is generated by those tests. The original draft, snapshot and tests are preserved under `before_recovery_fix/`. Preparation/review snapshot files remain mutable pending root selection; refreshing their hashes is not approval.

Only after a separate root decision, exact review and a device-free gate could this prospective command be used:

```
/usr/bin/time -v -o launch.time env PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 python -B launch.py --release ROOT_RELEASE.json > launch.log 2>&1
PYTHONDONTWRITEBYTECODE=1 python -B recovery.py --directory .
```

No `ROOT_RELEASE.json` is supplied. Its required fields are `status: released`, `draft_review_manifest_sha256`, `device: cuda:N`, `reservation_id` and `cap_seconds: 792`. Root owns that decision and allocation. The second command is bookkeeping after the launch/time process has closed; it reconciles the closed outer clock and never initializes CUDA. The in-launch bounded CPU recovery has already restored both states/all slots; the post-exit audit adds no GPU work. After a future process exits, preserve a separate closed-log SHA manifest; do not include an open execution log in an allegedly final seal.
