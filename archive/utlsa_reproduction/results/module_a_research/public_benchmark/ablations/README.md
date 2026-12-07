> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/ablations/README.md`；源文件SHA-256：`5a4a303005be9768b31e804a6dfafd07c9ed63f3fc59e264c4338b861745188e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# E2 CPU preparation

This directory owns only the two new loss routes and their immutable E2 stages.
It reads the frozen A18 inputs and runtime; it never changes the running A18
stage, runner, analysis or RGE adapter. No GPU stage has been released here.

From this directory, with the existing TriShardBench Python environment:

```bash
python -B validate_cpu.py
python -B runner.py prepare --stage-dir stages/e2-dev-v1
python -B runner.py verify --stage-dir stages/e2-dev-v1
```

Root reviews the input seal and creates a separate release using the A18 release
schema, `approved:true`, matching independent-review SHA and these allowed modes:

```json
{
  "generate:block0": {"device": "cuda:3", "hard_limit_seconds": 2160.0},
  "generate:block1": {"device": "cuda:3", "hard_limit_seconds": 2160.0},
  "score": {"device": "cuda:3", "hard_limit_seconds": 720.0}
}
```

Only after that release, the prospective commands are:

```bash
python -B runner.py generate --stage-dir stages/e2-dev-v1 --block block0 --release ROOT_RELEASE
python -B runner.py generate --stage-dir stages/e2-dev-v1 --block block1 --release ROOT_RELEASE
python -B runner.py recover --stage-dir stages/e2-dev-v1
python -B runner.py score --stage-dir stages/e2-dev-v1 --release ROOT_RELEASE
python -B runner.py recover --stage-dir stages/e2-dev-v1
python -B analyze_e2.py bind-a18 --stage-dir stages/e2-dev-v1 --snapshot A18_FINAL_RECOVERY
python -B analyze_e2.py analyze --stage-dir stages/e2-dev-v1 --snapshot E2_FINAL_RECOVERY
```

The unchanged A18 guard starts this directory's `runner.py` because its command
is relative to its own `__file__`. Its independent process clock includes all
verification, imports, loads, saving and failures; blind resumes share the
remaining released cap. There is no CLI smoke stage, new optimizer implementation,
RGE decision gate, external download or model inference in CPU commands.

`protocol.md` is the prospective scientific contract. `loss_backend.py` inherits
A18's Adam adapter and objective call/deadline logging, directly calls the same
A15 update function, and routes only the registered loss. `runner.py` imports
the **original function objects** for trajectory execution, scoring, verification,
release verification, score-ledger recovery and cost reconciliation. Small
schedule/seal/CLI wrappers remove smoke and duplicate clean controls and expose
new method identities. `guard.py` is an explicitly retained byte-identical A18
copy; no A18 module global is reassigned.

Preparation copies source/target WAVs, tokens and six UTLSA initial-state files
without deserialization or regeneration. Each file is shared by the two arm
entries in `pairs.json`; the first load accepts only the pristine UTLSA state.
Subsequent state files identify the actual arm, A15 update and Adam class and
reject a cross-arm resume. Model identities use A18's prior full-weight hashes
and exact current metadata/small-file verification without rehashing weights.

The only update instrumentation difference is finite/nonzero per-proxy checks
on the first two formal updates, using A15's existing smoke diagnostics without
its smoke stopping rule. This stays in the original 300-second allocation and
adds no decode or restart. The full-frame objective uses `mask=False`; CE retains
the frozen tokens, EOS, decoder CE mean and ×1000 factor. See
`difference_from_a18.json` for the explicit implementation boundary.

CPU checks cover exact update equivalence, loss routing/masking/CE scale,
initializer bytes and tensor identity, checkpoint arm rejection and optimizer
resume, 12/36/144 slot identity, 5-second cutoff rules, known failure vs unknown,
no-overwrite, interrupted ledgers, whole-matrix denominators and imported cost
separation. Their reports are published once with current source SHAs. The
unmodified A18 checkpoint implementation is exercised with tiny CPU fixtures;
its already measured 14-second I/O benchmark is not repeated.

`analyze_e2.py bind-a18` is intentionally deferred until generation is sealed. It
locks the original UTLSA/clean 120 rows and exact original raw-ledger row hashes;
new scoring retains only 144 rows. This preserves original cost ownership and
prevents recycled decodes from appearing as new queries. All stage files and
analysis imports refuse overwriting. Missingness is preserved in all six-pair
denominators. No inference interval or confirmation decision is produced.
