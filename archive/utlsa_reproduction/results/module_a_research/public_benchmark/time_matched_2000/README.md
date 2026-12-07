> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time_matched_2000/README.md`；源文件SHA-256：`eee6e66e51dfdc001e5d37f25f92c2c61cbd7494f876f7f3bced797951a1f868`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Phase1: UTLSA2000 time anchors

CPU-prepared continuation stage; GPU execution requires root's later exact-stage
release and approved independent review. Only six UTLSA anchors are executable in
this version. Comparison/ASR functions will be a separately sealed phase2 after
the actual six time anchors and remaining budget are reviewed.

From this directory, with the frozen interpreter:

```bash
PY=$WORKSPACE/TriShardBench/.venv/bin/python
$PY -B -m unittest -v test_guard_cpu
$PY -B runner.py prepare --stage-dir stages/anchor-draft-v3
# Or individual CPU operations on an already prepared stage:
$PY -B runner.py verify --stage-dir stages/anchor-draft-v3
$PY -B runner.py recover --stage-dir stages/anchor-draft-v3
$PY -B runner.py seal-time --stage-dir stages/anchor-draft-v3
```

`seal-time` refuses until all six anchors have exact2000 state/WAV commits and
acknowledged1000/1500/1800/2000 times. `recover` waits for **all** independent
guards to close and retains every unknown, failure and torn ledger. Existing
stages and output directories are never overwritten. Old stages/seals are read
only; imported full-state bytes and identities are preserved.

Only after root release, one job per pair:

```bash
$PY -B runner.py generate-anchor --stage-dir stages/anchor-draft-v3 --pair public-dev-01 --release /absolute/root-anchor-release.json
```

Pairs01/05 use GPU0 sequentially;02/06 GPU1 sequentially;03 GPU2;04 GPU3. Root may
run four physical devices concurrently. Locks/open-job checks forbid two jobs on
one device. Pair cap1500s; GPU0/1 cumulative caps3000s each, GPU2/3 caps1500s each.
All attempts share9000 device-seconds=2.5GPUh; remaining time does not reset.
Each worker clock includes imports, verify, model loads, restore, target setup,
all full saves and discarded work. max(internal/external) per job is charged.
Each standalone launcher owns one job. Parent CPU user/system time includes its
whole process lifetime (imports and pre-guard verify); worker/descendant CPU is
counted once from the guard's reaped-children delta, without adding internal CPU.

Release schema follows A18's authentication model, with phase-specific keys:
`schema:1, approved:true, owner:root, input_seal_sha256,
independent_review:{path:absolute,sha256}, allowed_modes:{anchor:gpu0:{device:
cuda:0,hard_limit_seconds:3000}, ...}`. The other group caps/devices must match the
sealed config. This README is not a release and no approved release is created
by preparation/tests.

`time_tau.json` freezes each pair's nominal old300s plus actual new continuation
clock at four exact update endpoints. New-only equal time must be distinguished
from historically unequal prefix actual time, shared load and lost tail cost.
Old GPU3/300W prefixes followed by pair-bound220W/300W devices are mixed hardware
histories, without a bitwise reproducibility claim. See [protocol.md](protocol.md).
