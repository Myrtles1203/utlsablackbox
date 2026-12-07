> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_comparison/README.md`；源文件SHA-256：`d120bb3b3e901116009ab4486abb39626c85431fd92f52338a1e1d9c30d0b130`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Phase2 CPU draft

Independent six-method comparisons at the four actual UTLSA anchor times. Frozen
anchor code/stages are read only. No real stage is prepared until all six anchors
have sealed `time_tau.json`; root must separately release comparison and scoring
budgets after independent review. Current preparation executes no GPU/model/ASR.

From this directory, using the exact frozen environment:

```bash
PY=$WORKSPACE/TriShardBench/.venv/bin/python
$PY -B -m unittest -v test_cpu
# Only after root notifies that actual time_tau is final:
$PY -B runner.py prepare --stage-dir stages/comparison-draft-v1 --anchor-stage /absolute/final-anchor-or-extension-stage --methods rge dgwe ce_sum full_frame union_window rge_noise0
$PY -B runner.py verify --stage-dir stages/comparison-draft-v1
$PY -B runner.py recover --stage-dir stages/comparison-draft-v1
```

Prepared stage and output paths cannot be overwritten. `planning.json` uses actual
anchor times for the36 comparison jobs' common clocks plus one5s cleanup allowance
per cell; scoring cap is separate. This is a proposal, not a release or budget
write. Release schema uses original root/independent-review/input-seal binding
with `allowed_modes` keys `compare:gpu0` through `compare:gpu3`, and `score`.
Device/group grants cannot exceed sealed measured caps. No phase1 grant authorizes
phase2. Parent lifetime CPU plus worker children delta count once, as in the
reviewed phase1 v3 guard (byte-identical local copy).
Comparison grants must explicitly set `allowed_methods`, e.g. `["rge"]`. A valid
group grant cannot launch DGWE/other methods unless they are listed. An all-seven
stage can therefore release only RGE first; the other five methods stay planned
unknown in all672 slots until a later release or explicit final unknown closure.

The command above proposes all seven total methods. Budget/scope is still root's
decision. `frozen_manifest.json` records the exact methods, primary utlsa/rge,
six pair IDs, four anchor labels/models and expected slots:672 for all seven,
or192 if root explicitly freezes only the two primary methods (`--methods rge`).
No runtime path drops methods for budget. The selected final anchor stage can be
original v3 or the separately reviewed extension; its actual time seal is bound
by SHA. Each endpoint/canonical row exposes `metadata_path` and `metadata_sha256`
for the small original snapshot JSON (SNR/Linf), including inherited/fallback
candidates. No audio/state loading is needed for downstream diagnostics.

Only after root releases the exact prepared seal, for each fixed method-order
wave run pairs01–04 concurrently on their bound four cards, then05/06 tail:

```bash
$PY -B runner.py generate-comparison --stage-dir stages/comparison-draft-v1 --pair public-dev-01 --method rge --release /absolute/root-phase2-release.json
# After all parallel guards close:
$PY -B runner.py recover --stage-dir stages/comparison-draft-v1
# After all36 comparisons close; unknowns require root's explicit closure choice:
$PY -B runner.py seal --stage-dir stages/comparison-draft-v1
$PY -B runner.py score --stage-dir stages/comparison-draft-v1 --release /absolute/root-phase2-score-release.json
$PY -B runner.py recover --stage-dir stages/comparison-draft-v1
```

Methods order is rge,dgwe,ce_sum,full_frame,union_window,rge_noise0. All42 outcomes
and168 candidate cells must uniformly seal before672 new reads. Fallback is a
registered held old300 waveform, only eligible after normal budget closure;
infrastructure unknowns are retained. Do not use `--seal-unknown` while same-state
authorized recovery remains intended. No comparison/gate/CI/cost total is decided
by this implementation. See [protocol.md](protocol.md) for clock and cleanup,
historical/new cost boundaries, scientific keys and concurrency limitations.
Revision2 retains earlier ACK-qualified cutoffs after an external interruption
using prior+max(closed job clocks), while preserving later unknowns. The previous
standby and source snapshot remain under revisions/standby-v1-before-recovery-auth/.
