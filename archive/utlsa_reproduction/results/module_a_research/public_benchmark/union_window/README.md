> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/union_window/README.md`；源文件SHA-256：`300be937aae6ee028347f8e7b2536c1a4023132c23fa45235d9256cde708402a`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# UTLSA-union-window-v1 CPU preparation

This owned directory introduces only a fixed union-duration K over the original
full encoder objective. The prospective adaptive-development contract is in
`protocol.md`; `selection_feedback.json` records the A18/E2 feedback already used.
No GPU reservation or release is created here.

```bash
python -B validate_cpu.py
python -B runner.py prepare --stage-dir stages/union-dev-v1
python -B runner.py verify --stage-dir stages/union-dev-v1
```

The runner is a narrow copy of the already reviewed E2 CLI/schedule/seal wrapper,
with the two arms changed to one union-window arm, 6/18/72 new slots, 1080-second
generation blocks and stage-local sample metadata injection. Core trajectory,
save, clock, reserve, score and accounting remain original A18 function objects.
The watchdog is byte-identical to A18. `difference_from_a18.json` enumerates this
boundary; CPU AST checks verify that the unchanged wrapper functions still match
E2. No historical globals, files or source schemas are reassigned.

`loss_backend.py` calls the unchanged A15 update through A18's non-UTLSA closure.
The state names `union_window`/`union_encoder`, Adam and the fixed window rule,
and rejects optimized UTLSA or other-arm checkpoints. A pristine UTLSA initializer
is accepted without new sampling. Target setup calls original `set_target` on the
complete target and checks its 1500-position shape before setting K. The original
forward performs masking/averaging unchanged. `for_stage` supplies actual checked
source sample counts via a closure; tokens remain a byte-identical copy.

Tests focus on K boundaries, three-proxy target SHA/shape and mean normalization,
exact short-source loss/gradient/A15 update identity, real saved initial bytes,
arm-resume rejection, 6/18/72 and 144-import mapping, no-overwrite and separated
cost. Previously reviewed lower-level full-save/guard tests are reused rather
than repeated. No ASR model, CUDA context or downloaded data is used.

After independent review and root's later release, the allowed modes use the
same release schema as A18, targeting this exact input seal:

```json
{
  "generate:block0": {"device": "cuda:3", "hard_limit_seconds": 1080.0},
  "generate:block1": {"device": "cuda:3", "hard_limit_seconds": 1080.0},
  "score": {"device": "cuda:3", "hard_limit_seconds": 720.0}
}
```

Prospective execution and recomputation commands:

```bash
python -B runner.py generate --stage-dir stages/union-dev-v1 --block block0 --release ROOT_RELEASE
python -B runner.py generate --stage-dir stages/union-dev-v1 --block block1 --release ROOT_RELEASE
python -B runner.py recover --stage-dir stages/union-dev-v1
python -B runner.py score --stage-dir stages/union-dev-v1 --release ROOT_RELEASE
python -B runner.py recover --stage-dir stages/union-dev-v1
python -B analyze_union.py bind-prior --stage-dir stages/union-dev-v1 --a18-snapshot A18_FINAL_RECOVERY --e2-snapshot E2_FINAL_RECOVERY
python -B analyze_union.py analyze --stage-dir stages/union-dev-v1 --snapshot UNION_FINAL_RECOVERY
```

Only after all new generation is sealed can `bind-prior` import original UTLSA
72 and full-frame 72 endpoint rows. Each row keeps its original slot/model/text,
candidate and input seals, canonical recovery, raw ledger/row SHA and prior cost
ownership. The 216-row comparison contains zero relabeled original results.
Imported rows add no new queries or GPU charges. All outputs refuse overwriting;
failed/unknown slots remain in the fixed denominator. There is no automated
confirmation release, inferential interval or hyperparameter selection.
