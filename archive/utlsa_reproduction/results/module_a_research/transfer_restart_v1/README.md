> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_restart_v1/README.md`；源文件SHA-256：`a1ba019eb99203d5b4db30ebd11300634d360d1d3dbc6e6ece8b3062791cbed6`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

`UTLSA-fresh-restart-seed1-v1` runs one newly initialized branch for each of the
six original development pairs. It imports the existing A15 update, A10 masked
encoder objective/model loader, A18 snapshot writer/scorer, and reviewed guard.
It does not load an A23/v1/v2 perturbation or Adam history.

Each pair uses its own new CPU `torch.Generator` with seed1. The raw draw is
`uniform_(-epsilon, epsilon)`, saved before projection. Initialization then sets
`delta = clamp(source + raw_draw, -1, 1) - source`; no normalization, rescaling,
source/target adjustment, or target-based initialization occurs. This explicit
initial waveform projection is part of this new version. The new Adam has
lr=.003, empty moments, and outer step0. The absolute limit is4000 completed
updates or1500s per branch, including imports, model loading, target-cache
setup, saving and failed/resumed work.

The selected global epsilon is supplied by the root **after** second-wave
generation and scoring close. Its preregistered rule is: choose the epsilon
with more large-v3 whole-sentence hits over all six pairs; ties choose .05.
WER is not used, and epsilon is shared across all pairs. This wrapper never
implements per-pair/victim checkpoint selection or additional restart seeds.

Use `$WORKSPACE/TriShardBench/.venv/bin/python -B`:

```bash
python -B cpu_check.py
python -B runner.py prepare --stage-dir stages/seed1-v1 --preregistration /absolute/root-preregistration.md --epsilon .05 --routes /absolute/routes.json
python -B runner.py verify --stage-dir stages/seed1-v1
python -B runner.py generate --stage-dir stages/seed1-v1 --branch public-dev-01--eps050--seed1 --release /absolute/root-exact-release.json
python -B runner.py recover --stage-dir stages/seed1-v1
python -B runner.py seal --stage-dir stages/seed1-v1
python -B runner.py score --stage-dir stages/seed1-v1 --release /absolute/root-exact-release.json
python -B runner.py recover --stage-dir stages/seed1-v1
```

The `.05` example is not an epsilon decision. `--epsilon` must be the root's
actual selected `.05` or `.10`. Routes map every `public-dev-XX` pair to
`cuda:0`/`cuda:3`; omitted routes default to GPU0. The branch ID changes to
`eps100` for .10. Existing stages cannot be overwritten. CPU preparation seals
raw draws, new fullstate, FLOAT waveforms, source/target identities and cached
model identities. It performs no model inference or CUDA initialization.

After target-cache setup, a first start restores seed1 CPU/Python/NumPy RNG
and explicitly seeds the selected CUDA device with1. Recovery instead restores
the checkpoint's CPU/CUDA RNG and Adam state without reseeding. The original
raw draw never changes on recovery. A retry receives only the same branch's
remaining1500s, using max(internal,external) once per unique closed job.

All six outcomes are sealed before24 formal four-model readouts (18proxy,
6large-v3), under a separate300s cap. Old clean controls are reused. Candidates
are the last complete budget-eligible acknowledged saves; uncommitted tails
are not scored. Actual steps are reported, and missing/failed outcomes retain
their slots. External/resource interruption is unknown; numeric failure is a
known miss. No historical generation/scoring fee is charged again.

The root owns preregistration, budget and exact release. This CPU draft creates
no real stage or release and cannot launch before the root's second-wave gate.
The guard/candidate-seal/score rules are inherited from the prior harness.
