> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_boost_v2/README.md`；源文件SHA-256：`bb1fe4c9111f8ae41d06688d96508bc1596d307af3f6e841849fa0757cde85ac`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

`UTLSA-warmstart-eps-lr-v2` extends the reviewed v1 harness to an explicit subset
or all six original A23 development pairs. It retains epsilon .05/.10, Adam
learning rate .003, original A15 updates/A10 encoder objective, FP32/SDPA,
decoder and constraints. Each branch stops at absolute4000 updates or1500s of
additional **recipe** time, including any imported v1 generation cost.
This is a new harness version, not a new optimizer or a fresh restart.

Use `$WORKSPACE/TriShardBench/.venv/bin/python -B`:

```bash
python -B cpu_check.py
python -B runner.py prepare --stage-dir stages/remaining-four-v1 --preregistration /absolute/root-preregistration.md --pairs 01 03 04 06
python -B runner.py prepare --stage-dir stages/all-six-v1 --preregistration /absolute/root-preregistration.md --pairs 01 02 03 04 05 06 --from-stage /absolute/transfer_boost_v1/stages/wave1-v1
python -B runner.py verify --stage-dir stages/all-six-v1
python -B runner.py generate --stage-dir stages/all-six-v1 --branch public-dev-01--eps050 --release /absolute/root-exact-release.json
python -B runner.py recover --stage-dir stages/all-six-v1
python -B runner.py seal --stage-dir stages/all-six-v1
python -B runner.py score --stage-dir stages/all-six-v1 --release /absolute/root-exact-release.json
python -B runner.py recover --stage-dir stages/all-six-v1
```

These are alternative preparation scopes, not instructions to run both. A
prepared stage is immutable and cannot acquire more pairs later. The default
scope is01/03/04/06, all routed to GPU0. `--routes routes.json` supplies an exact
mapping from selected `public-dev-XX` IDs to `cuda:0`/`cuda:3`; neither device is
claimed by CPU preparation. Use GPU3 only under the root's release when idle.

`--from-stage` accepts one already generation-sealed v1/v2 stage. Branches in
that stage import its same-epsilon final fullstate and exact waveform. Other
selected branches start from the original A23 UTLSA2000 state. A source endpoint
must be normally closed and preserve the same A23 origin and recipe. Adam,
global steps, delta, boosts and RNG remain; loading is followed by an explicit
lr=.003 assignment. No delta rescaling or fresh initialization occurs.

For each imported branch, `prior_recipe_seconds` is the upstream carried prefix
plus the sum of unique closed generation-job max(internal,external) costs.
That value reduces the branch's1500s remaining allocation, including lost work
and reload costs. It is not added to this stage's new-cost ledger. The A23
prefix is referenced and never charged again. Source fullstate/WAV/metadata,
candidate seal and cost evidence receive SHA bindings. `source_audit.json`
records restored step, state SHA, old/new lr and remaining allowance.

Four model slots are retained per registered branch: full six-pair scope has
12candidate cells/48reads; four-pair scope has8/32. All registered outcomes seal
before scoring. Unknowns are retained; numerical failures are known misses.
Only the last complete budget-eligible save is selected, without ASR selection.
The same independent guard, saver and scorer as v1 are reused. Each release
must explicitly list permitted branches and registered GPU-group caps; the
score cap is300s. Recovery uses only the remaining allocation and same fullstate.

CPU checks use tiny actual A15/Adam updates and `/dev/shm`, without models,
CUDA or ASR. No actual stage or GPU release is created by this draft itself.
