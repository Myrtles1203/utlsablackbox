> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/analysis/README.md`；源文件SHA-256：`5fbd18cb167aacb7422a4dc8c8836ec5a31e64746fbf9d5248d5a41b86e87229`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# LibriSpeech100 CPU analysis

This entry point analyzes the preregistered **prospective development** panel:
100 new dev-clean source–target pairs, 34 source speakers (32 × 3 pairs and
2 × 2 pairs), ten fixed targets × ten distinct speakers. It does not constitute
the protected test-clean60 confirmation. Six targets are reused development
targets. The five methods are fixed as `utlsa`, `rge`, `dgwe`, `ce_sum`, and
`full_frame`; UTLSA minus original RGE is always the primary comparison.

Use a CPU Python with NumPy and SciPy. Validation used the already installed
`$WORKSPACE/anaconda3/bin/python` (NumPy 2.1.3,
SciPy 1.15.3); the default `VLMTransfer` environment lacks SciPy. No dependency
installation is needed. From the repository root, after real canonical scoring
results exist:

```bash
$WORKSPACE/anaconda3/bin/python -B \
  results/module_a_research/librispeech100/analysis/analyse.py \
  --manifest results/module_a_research/librispeech100/data/manifest.json \
  --rows results/module_a_research/librispeech100/engine/stages/STAGE/scoring/recovery-NNN.json \
  --out results/module_a_research/librispeech100/analysis/reports/REPORT
```

`STAGE`, `NNN`, and `REPORT` are placeholders for the selected canonical recovery
and a new output directory. Inputs are read-only. The output contains
`analysis.json` and `analysis.md`, including input/script/shared-core hashes.
The command rejects absent inputs, duplicate scientific score slots, inconsistent
saved text metrics, and a panel with no observed primary readout or explicitly
classified algorithm failure. It does not create an all-zero measured table
from an unrun or wholly unscored stage. There are no model imports, GPU calls,
network access, or audio reads.

The manifest uses `records` with `id`, string `speaker_id`, `target_id`, and
`target_text`. Source IDs, duration seconds (`duration`, `duration_seconds`, or
`source_duration_seconds`), and `stratum`/`duration_stratum` are checked when
present (`source_duration` is also accepted); absent duration metadata is
reported as unreported. The CLI reads one
A18-compatible canonical JSON object containing `rows`, rather than merging
attempt ledgers or multiple recovery snapshots. Endpoint rows use `pair_id`,
`method`, `model`, `endpoint_seconds`, `slot_id`, and status
`complete`/`failed`/`infra_unknown`. Clean-source/clean-target rows never add to N.
Other endpoints never replace the fixed **1500 s, large-v3** primary endpoint.

Scoring is independently recomputed from original `text`: lowercase
`[a-z0-9]+` whole-sentence token-sequence equality, literal raw-string equality,
and target word edit distance/WER. The saved `target_metrics` regex token lists,
exact-match fields, edit distance and WER must agree. Saved reference metrics and
A18 `primary_hit` are checked too. Native `token_ids` are preserved and checked
as nonnegative integer lists; they are not reverse-decoded or treated as words.
Candidate paths, SHA256 values, job/slot identities and original ASR text remain
traceable in JSON. Candidate bytes are not verified by this analysis; engine
seals and recovery establish their provenance.

An explicit `failed` row with `failure_category="algorithm"` is a known miss.
Infrastructure unknowns, missing rows and potentially truncated reads are
unknown. A18's saved truncated `primary_hit=false` is checked for compatibility
but never silently converted to a known miss in this analysis. All rates and
paired comparisons retain all 100 pairs. Known hits/misses/unknowns, separate
truncation counts and logical worst/best all-N difference bounds are reported.
Raw-exact has the same conservative unknown handling. WER is descriptive on
completed, untruncated decodes only, with its own explicit scorable denominator;
failures and unknowns receive no invented WER. Diagnostic text matches including
truncated text are labeled separately.

When all 100 outcomes in a comparison are known, the paired differences enter
OLS with a ten-target one-hot design, uniform target contrast, source-speaker
clusters and the existing independently R-validated
`public_benchmark/confirmation_statistics/cr2.py`. Its CR2 covariance and
contrast-specific Satterthwaite 95% CI are reused without changing the original
strict 60-pair analyzer. A reportable interval requires at least ten discordant
speakers, ten nonzero contrast residual-score speakers, df ≥ 5, nonconstant pair
differences and variance > 1e-14 (score tolerance 1e-12). These are inherited local
sparse reporting rules, not a uniform binary-data coverage guarantee. A failed
gate yields `ci_95=null` and `insufficient`, even for all-zero data; `[0,0]` is
never reported as evidence of equivalence. Unknown outcomes do not enter an
imputed or complete-case CR2 fit.

The original +10 percentage-point candidate magnitude is retained: lower CI
bound > .10 gives `support`; upper bound < .10 gives `not_at_threshold` for that
magnitude; otherwise `insufficient`. Neither decision establishes formal
held-out confirmation. Secondary UTLSA-versus-DGWE/CE/full CIs are descriptive,
use the same reporting gates, have no multiplicity adjustment and never choose
a replacement baseline. Per-target, speaker and duration summaries have no
separate inferential interpretation. Per-model and four-model joint descriptions
retain 100 pairs; correlated readouts never become independent observations.

Run the focused CPU tests:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
  $WORKSPACE/anaconda3/bin/python -B -m unittest discover \
  -s results/module_a_research/librispeech100/analysis -p 'test_*.py' -v
```

Tests generate only explicitly marked `synthetic=true` fixtures in memory or a
temporary directory. Their paths, IDs and report evidence labels say synthetic;
no synthetic report is published as an experiment result. Checks include the
balanced repeated-speaker design, hand-calculated four cells and unknown bounds,
metric/token mismatches, duplicate reads, degenerate sparse cases, actual calls
to the shared CR2 core, a sample-mean special case and agreement with its already
archived independently executed author-R general-design reference. Tests read
those existing reference CSVs without rewriting them or rerunning R.
