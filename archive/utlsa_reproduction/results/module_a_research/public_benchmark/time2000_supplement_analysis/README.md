> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement_analysis/README.md`；源文件SHA-256：`dc424cf49a26faf4c26e6b78c2d68b129ce172f9dfa771f778669075dff800cb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Supplement288 CPU analysis preparation

Actual source binding is in `binding_supplement_dev_v1.json`; final candidate
and canonical SHA values remain null until root provides closed scoring.
The three methods are original UTLSA/full-frame/CE, with two exploratory
reference comparisons and no primary pair. Six known development pairs remain
N6. Original RGE primary is linked separately and never merged into this matrix.

```bash
python3 -B -m unittest -v test_scope
python3 -B driver.py prepare --out prepared/supplement-dev-v1
```

The preparation command reads frozen JSON/metadata only, including24 original
anchor snapshots and exact source/time/scope seals. It opens no audio, tensor
state, live ledger or ASR output. Paths cannot overwrite previous outputs.

After root supplies actual final hashes, use a fresh report directory:

```bash
python3 -B driver.py analyze --out reports/final-001 \
  --canonical /absolute/bound-supplement-stage/scoring/recovery-NNN.json \
  --canonical-sha256 ACTUAL_FINAL_CANONICAL_SHA256 \
  --candidate-seal-sha256 ACTUAL_FINAL_CANDIDATE_SEAL_SHA256
```

All288 planned slots/72cells, full raw recovery, snapshot identities and original
UTLSA mappings must match before publishing. The96 planned repeated UTLSA
positions are compared with their prior same-byte positions for readout
repeatability; they add no independent N and cannot replace previous outputs.
Actual query attempts are counted from durable query-start records, including
failed attempts and retries. Unattempted unknown slots contribute no query;
planned288/96 positions are kept separate from actual attempts and job cost.
Full job cost history is deduplicated and root/controller budget context can
be supplied separately with `--root-cost-context PATH
--root-cost-context-sha256 SHA`. No GPU, model, ledger edit, confirmation CI,
formal threshold or research-selection action is implemented.

`core.py` is a source-SHA-recorded primary copy with scope/contrast changes only.
`provenance_helpers.py` copies passed metadata/raw-ledger/cost primitives;
its raw audit count changes192 to the manifest's actual slot count. Driver
candidate/metadata joins are the same passed logic generalized to72/288.
Original primary source files are untouched. See `protocol.md` for the full
prospective analysis contract and adaptive selection boundary.

The P2 query-count correction is documented in `cpu_delivery_v2.json`.
Original draft hashes and driver bytes remain in `revisions/`; the v1 prepared
artifact is source binding only and must not be interpreted as executed reads.
