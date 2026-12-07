> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_analysis/README.md`；源文件SHA-256：`bc2b6b6af3804d9472fcd660d53ed3d130482306acd079767df372f9261137fb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Time2000 analysis preparation

CPU-only protocol and independent analysis core. The actual primary192 source
has now been bound to the root-provided input seal, frozen manifest and complete
six-anchor time_tau in `binding_primary_rge_v1.json`. No live anchor state or new
score has been read by preparation. Final candidate/canonical SHA values remain
pending until root notifies closed scoring. This package does not execute models,
alter the executor, select candidates or make budget/research decisions.

```bash
python3 -B driver.py prepare --out prepared/primary-rge-v2
```

That preparation has already completed and cannot be overwritten. Its report
is source/slot binding evidence, **not an analysis of recovery-001**. The known
zero-query recovery-001 placeholder is rejected by SHA. After root supplies the
final score/candidate hashes, run the explicit final interface with real values:

```bash
python3 -B driver.py analyze --out reports/final-001 \
  --canonical /absolute/bound-stage/scoring/recovery-NNN.json \
  --canonical-sha256 ACTUAL_FINAL_CANONICAL_SHA256 \
  --candidate-seal-sha256 ACTUAL_UNIFORM_CANDIDATE_SEAL_SHA256
```

The driver does not discover a latest recovery. It requires the exact primary
stage, uniformly sealed48 endpoints, all192 canonical slots, matching raw token/
text records and durable query starts. It reads only small JSON/JSONL metadata,
including SHA-bound snapshot JSON for SNR/L∞/steps; it never opens WAV or tensor
state contents. Complete raw strings are independently rescored, with logical
unknown bounds and no population CI or+10pp decision. Outputs include JSON,
Markdown and slots/endpoints/paired/proxy-victim/jobs/allowed-actual/old300-link
CSV, all under a new owned directory after checks finish.

Old public costs reuse the exact immutable v2 cost snapshot; all closed original
and extension anchor jobs and new comparison/scoring jobs are deduplicated by
physical job path, max internal/external once. Old300 rows are provenance links
with zero extra charge, queries or N. CPU user/system are external once. Actual
concurrent shared-filesystem/fsync wait stays in wall cost; these clocks do not
measure pure GPU compute. Optional `--root-cost-context PATH
--root-cost-context-sha256 SHA` preserves an explicit root/controller/budget
record separately without inventing a charge or a settled global balance.

`protocol.md` fixes original UTLSA versus original RGE, N=6, four predetermined
anchor times, false versus null failures, logical bounds rather than CIs,
offline first-observed/peak labels and unique-job resource accounting. The user
has retained the24GPUh global/15GPUh public-stage caps and selected the original
UTLSA+RGE comparison first: **2methods×6pairs×4cuts×4models=192score slots**.
`scope_contract_primary192.json` freezes that scope decision; real stage/source/
tau/seal binding remains pending. The previous seven-method672-slot plan is an
unexecuted draft. Five later ablations require separately authorized stages and
reports; they cannot silently change this comparison or its denominator.
`schema_binding_draft.json` contains no fictitious final times, seals or scores.

The previous `cpu_preparation_manifest.json` remains a historical snapshot of
the earlier all7 CPU draft. Its document hashes predate this scope update; code
and prior test evidence remain unchanged. No tests or heavy I/O were repeated
for this documentation/contract-only change.

`core.py` accepts explicit in-memory records and retains its prior tested code
unchanged. Eight small driver fixtures (original six plus two review regressions)
were run for this implementation,
using `/dev/shm` for temporary files. The old `framework.py` and
`schema_binding_draft.json` remain historical draft inspection artifacts; actual
use is `driver.py` with `binding_primary_rge_v1.json`. Existing core tests were
not repeated. Independent review's two join findings were fixed: canonical is
fully reconstructed from raw score recovery so completed reads cannot become
unknown, and snapshot pair identity plus original sealed UTLSA candidate/time/
state mapping are required. `prepared/primary-rge-v1/` preserves the earlier
preparation; `prepared/primary-rge-v2/` binds the revised code and stronger joins.

Actual primary192 scoring is now closed and was analyzed with the reviewed
driver unchanged. `reports/primary-rge-final-v1/` contains the full192 raw-text
rescoring,48 endpoint metadata joins and31 unique physical jobs. The report JSON
SHA is `a8f708073d9ad748f044cead413b0ce75c4da6cd9c49fad86f4968c16e0b23f6`.
`reports/primary-rge-final-context-v2/` adds the compact four-cut table, exact
copied root budget snapshot and bounded mechanism interpretation; it does not
alter the full report or charge any new work. Context-v1 is retained with the
same summary JSON and an earlier Markdown table rendering.

The source report's `command` records the exact driver invocation and its
`input_sha256` binds all136 metadata/code files read. `summarize_final.py`
recomputes the append-only summary from three explicit SHA-bound report/budget/
historical-clean sources. No live supplement stage or its placeholder is used.
