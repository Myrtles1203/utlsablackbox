> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_boost_v1/README.md`；源文件SHA-256：`03c7ba5071f6da5c75771814e04dc8c30748d637a755f540ff04461c42c40327`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

`UTLSA-warmstart-eps-lr-v1` is an exploratory continuation of the sealed A23
UTLSA2000 states. It imports the original A15 update, A10 masked encoder
objective/model loader, A18 snapshot writer and four-model scorer. Only epsilon
(.05/.10) and loaded Adam learning rate (.003) change. Adam moments, global
steps, boosts, perturbation and RNG continue; the perturbation is not rescaled.

Use `$WORKSPACE/TriShardBench/.venv/bin/python -B`.
Paths below are relative to this directory:

```bash
python -B cpu_check.py
python -B runner.py prepare --stage-dir stages/wave1-v1 --preregistration preregistration.md
python -B runner.py verify --stage-dir stages/wave1-v1
python -B runner.py generate --stage-dir stages/wave1-v1 --branch public-dev-02--eps050 --release /absolute/exact-release.json
python -B runner.py recover --stage-dir stages/wave1-v1
python -B runner.py seal --stage-dir stages/wave1-v1
python -B runner.py score --stage-dir stages/wave1-v1 --release /absolute/exact-release.json
python -B runner.py recover --stage-dir stages/wave1-v1
```

Preparation refuses existing stages. Generation/scoring require the exact input
seal, root approval and approved independent review. The release has `schema:1`,
`owner:"root"`, `approved:true`, `input_seal_sha256`, an `independent_review`
object (`path`, `sha256`), `allowed_branches`, and `allowed_modes`. Mode keys are
`generate:gpu0` (device `cuda:0`, group cap at most1000s), `generate:gpu3`
(`cuda:3`, at most1000s), and `score` (`cuda:3`, at most300s). Caps are cumulative
closed unique-job maxima; each generation branch has a separate500s ceiling.

Run `public-dev-02--eps050` on GPU0 and `public-dev-05--eps050` on GPU3 first;
then `public-dev-02--eps100` and `public-dev-05--eps100` on the same respective
devices. Each branch independently loads its original A23 state. Generation
stops at absolute4000 updates or its all-inclusive500s cap, whichever occurs
first. Imports, loading, target setup, recovery, updates and saving count.
The selected candidate is the last complete acknowledged save within that
cap. The first new update and absolute4000 are saved; no unsaved tail is scored.
The old2000 candidate can be a fallback after a normal zero-update closure.
External/resource failures remain unknown; numerical failure is a known miss.

Only recover after all guards close. A retry uses the same branch's last full
eligible state and remaining500s allocation; it cannot restart a terminal
branch. Explicit `seal --seal-unknown` closes unresolved branches as unknown.
All four outcomes seal before the16 formal readouts (12proxy/4large-v3).
Old clean controls are reused; no new clean-control queries are added.
Results, truncated reads, misses and unknowns stay in the complete matrix.

The separate preflight smoke is an independent acceptance check and is never
used as a formal branch's starting state. This harness does not reserve budget
or issue a release. CPU validation and its initial fixture failure are retained
under `validation/`; no historical code, stage or state is overwritten.
