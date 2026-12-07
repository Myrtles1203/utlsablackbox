> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/anchor_extension/README.md`；源文件SHA-256：`0a98c25aa0a3c00a62152b77314e14392bd075a6d2e5870d8b7182211703b5d1`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Anchor extension CPU standby

Only after root confirms all six original guards closed:

```bash
PY=$WORKSPACE/TriShardBench/.venv/bin/python
$PY -B -m unittest -v test_bridge
$PY -B runner.py prepare --stage-dir stages/extension-draft-v1
$PY -B runner.py verify --stage-dir stages/extension-draft-v1
```

CPU check passed; original failed timing-fixture logs and shared-I/O competition
are retained under validation/. Future fixture scratch is/dev/shm. No real stage
has been prepared yet and no GPU result exists in this extension directory.

The new stage imports latest complete state bytes, original identities and
already eligible endpoint ACKs. Completed2000 pairs cannot rerun. CPU preparation
is not a release. Root must bind the exact new seal/review and measured extra
allocation; then only unfinished eligible pairs may use:

```bash
$PY -B runner.py generate-extension --stage-dir stages/extension-draft-v1 --pair public-dev-02 --release /absolute/root-extension-release.json
# After all new guards close:
$PY -B runner.py recover --stage-dir stages/extension-draft-v1
$PY -B runner.py seal-time --stage-dir stages/extension-draft-v1
```

Pair cap2000s includes **all old and new** closed job costs. A new worker receives
only2000-oldcost-newretrycost, further limited by root's remaining group grant.
Old cost carries the clock but is never billed again. The worker calls the
unchanged original run_anchor function directly; no old worker/global/file is
modified. Existing stages/output paths cannot be overwritten. No comparator or
ASR exists in this entry point. See [protocol.md](protocol.md).
