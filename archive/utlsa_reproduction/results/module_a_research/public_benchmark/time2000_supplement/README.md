> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement/README.md`；源文件SHA-256：`56f0f6fa11187c820fde2ffbfe69ed6c8b10f803c66cf74e593655005981ce47`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Supplement CPU standby

No real stage, GPU result or release exists here. This separate exploratory
proposal adds original `full_frame` and `ce_sum` at the existing UTLSA anchor
times. Root first settles the primary result/cost and chooses an affordable scope.
Old primary and anchor files remain read only.

The changed scope's tiny check uses tmpfs and no model/state/audio:

```bash
PY=$WORKSPACE/TriShardBench/.venv/bin/python
$PY -B -m unittest -v test_scope
```

Only after a later explicit root instruction, prepare a fresh stage and verify it:

```bash
$PY -B runner.py prepare --stage-dir stages/supplement-v1 --anchor-stage /absolute/final-anchor-extension-stage --methods full_frame ce_sum
$PY -B runner.py verify --stage-dir stages/supplement-v1
$PY -B runner.py recover --stage-dir stages/supplement-v1
```

Prepare is not GPU release. Root release must bind its exact seal, independent
review, `allowed_methods` and per-device `allowed_modes`/caps. Then use the copied
reviewed entry for fixed four-card/two-tail waves, full_frame before ce_sum:

```bash
$PY -B runner.py generate-comparison --stage-dir stages/supplement-v1 --pair public-dev-01 --method full_frame --release /absolute/root-supplement-release.json
# Only after all new guards close:
$PY -B runner.py recover --stage-dir stages/supplement-v1
$PY -B runner.py seal --stage-dir stages/supplement-v1
# Separate root scoring release, after the unified candidate seal:
$PY -B runner.py score --stage-dir stages/supplement-v1 --release /absolute/root-supplement-score-release.json
$PY -B runner.py recover --stage-dir stages/supplement-v1
```

Full proposal:12 generation jobs,72 endpoint cells,288 new reads (216 proxy,
72 large-v3). It reuses24 UTLSA candidate WAVs but charges their96 decodes again.
No RGE state/generation/readout enters this stage. Existing stage paths cannot be
overwritten. See protocol.md, source_provenance.json and CPU validation summary.
