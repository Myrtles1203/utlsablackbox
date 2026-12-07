> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise_diagnostic/README.md`；源文件SHA-256：`8168f0d334c1f5bee62f7d11e02bf7c734ffaeb7a2360730d44cd537041c406b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# E3 uniform-noise diagnostic — CPU draft

This directory contains a reviewable draft for dev03/dev05, comparing the
original RGE noise amplitude with amplitude0 for20 complete updates. No real
E3 optimization, evaluation or ASR results exist. The prepared input seal is
draft evidence; it is not a protocol freeze or GPU release.

Run these commands from `public_benchmark/`, using the frozen A18 environment:

```bash
PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 \
 $WORKSPACE/TriShardBench/.venv/bin/python -B \
 noise_diagnostic/runner.py prepare --stage noise_diagnostic/stages/<fresh-name>

$WORKSPACE/TriShardBench/.venv/bin/python -B \
 noise_diagnostic/runner.py verify --stage noise_diagnostic/stages/e3-draft-v2

$WORKSPACE/TriShardBench/.venv/bin/python -B \
 noise_diagnostic/runner.py recover --stage noise_diagnostic/stages/e3-draft-v2
```

`prepare`, `verify` and `recover` are CPU-only. Preparation requires a fresh
child stage: existing stages and evidence are never overwritten. Recovery
publishes a new report and preserves all4 planned cells, including unknowns.
Use `--close-unknown` only for an explicitly chosen final closure; it seals
remaining unknown generation cells and prevents further generation changes.

The current reviewed-input candidate is `stages/e3-draft-v2/`. Earlier stages
and `validation-001/002/003` are retained preparation history. Review
`protocol.md`, `DIFFERENCES.md`, `CPU_VALIDATION.md` and `cpu_validation.json`
before deciding whether to freeze or execute anything.

The `run` mode requires a **separate root release** via `--release`, bound to
the exact stage seal and an approved independent review. This task creates no
release or GPU reservation. Any authorized execution shares one cumulative
720-second allocation on GPU3, including loading, optimization, evaluation,
every checkpoint, decoding, failures and exit. Recovery uses only the remaining
allocation; zero remaining time forbids restart. Completed20 candidates must
all be sealed before the12 proxy-only readouts. No large-v3 calls are planned.

CPU toy tests passed in the actual frozen Torch2.6.0 environment. They verify
RNG/optimizer/artifact/counting flow, not real proxy effectiveness or whether
the full GPU task fits720 seconds. Preserve prior evidence and use fresh
output directories for any later validation.
