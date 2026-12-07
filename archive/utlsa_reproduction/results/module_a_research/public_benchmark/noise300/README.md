> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise300/README.md`；源文件SHA-256：`a90c0f811f2a97c25c52d57dfcf55a3573191e884bf99cecd7535fb8da75a39d`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# noise300 CPU draft

Exploratory `RGE-sharedWhisper-noise0-300-v1`: six original A18 dev pairs,
noise amplitude0 only, original300s runner and100/200/300s endpoints. Read
[protocol.md](protocol.md) for the fixed matrix, recovery and stop rule. No real
noise300 candidates or readouts exist at CPU preparation; this is not GPU release.

Use the frozen A18 interpreter and a **fresh** stage name. Commands are shown from
this directory; prepared stages cannot be overwritten.

```bash
PY=$WORKSPACE/TriShardBench/.venv/bin/python
$PY -B -m unittest -v test_cpu
$PY -B runner.py prepare --stage-dir stages/noise300-draft-v1
$PY -B runner.py verify --stage-dir stages/noise300-draft-v1
$PY -B runner.py recover --stage-dir stages/noise300-draft-v1
```

To retain commands, stdout/stderr, SHA and CPU timing in one pass, use instead:

```bash
$PY -B validate.py --output-dir validation/cpu-v1 --stage-dir stages/noise300-draft-v1
```

`prepare`, `verify`, `recover` and reporting are CPU-only. Recovery preserves
unknown slots; it does not score or extend a budget. `--seal-unknown` closes
generation irreversibly, so root uses it only after deciding that authorized
recovery is finished. A later root release must bind this stage's seal and an
approved independent review. **Do not run these GPU commands before that release:**

```bash
$PY -B runner.py generate --stage-dir stages/noise300-draft-v1 --block block0 --release /absolute/root-release.json
$PY -B runner.py generate --stage-dir stages/noise300-draft-v1 --block block1 --release /absolute/root-release.json
$PY -B runner.py recover --stage-dir stages/noise300-draft-v1
$PY -B runner.py score --stage-dir stages/noise300-draft-v1 --release /absolute/root-release.json
$PY -B runner.py recover --stage-dir stages/noise300-draft-v1
$PY -B report.py --stage-dir stages/noise300-draft-v1 --canonical stages/noise300-draft-v1/scoring/recovery-NNN.json --output-dir stages/noise300-draft-v1/report-final
```

Generation is two serial GPU3 blocks capped at1080s each; scoring is capped720s.
All loading, I/O and failed/recovered attempts share these caps (planned total
.8 GPUh). Recovery only uses remaining allocation and the same saved state.
All six trajectories/18 endpoint outcomes must seal before any of72 new reads;
144 original RGE/UTLSA reads are imported without queries or duplicate costs.
No stage or output under A18/E2/E3, statistics, or `union_window` is written.
