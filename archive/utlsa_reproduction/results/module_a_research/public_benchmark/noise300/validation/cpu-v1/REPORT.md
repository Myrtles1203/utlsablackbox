> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise300/validation/cpu-v1/REPORT.md`；源文件SHA-256：`cc28240a76b93a9144631d1535d90a2871010ef047da70a595d51631cdab4200`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# noise300 CPU preparation evidence

All four recorded commands passed; five focused tests passed. The exact commands,
stdout/stderr SHA, exit status and timings are in `01.command.json` through
`04.command.json` and `summary.json`. No precheck failed and no failure evidence
was discarded. This report adds no runtime code or protocol changes.

The designated A18 interpreter was
`$WORKSPACE/TriShardBench/.venv/bin/python`.
Its sealed environment matched: Python3.12.12, torch2.6.0+cu124,
transformers4.51.3, torchaudio2.6.0+cu124, NumPy2.5.2, soundfile0.13.1.
Total command wall time18.784060s, CPU user21.215352s, system1.484287s;
GPU cost0. No model weights were loaded, no ASR ran, and no reservation or approved
root release was created. Model fingerprints/small dependencies were checked using
the original seal; large weights were not hashed again.

The five checks establish:

- All six original A18 RGE initial states match every tensor, Adam/momentum,
  progress/counter and RNG field after only `config.noise_amplitude=0`.
- Twenty tiny CPU updates per noise condition have identical observed dropout
  masks, augmentation-generator states and selected-proxy streams. Each adapter
  has300 real toy forward/autograd invocations,100 per proxy. Saving/reloading
  after update7 reproduces the remaining13 updates and complete state exactly.
  Wrong outer method, version and step identities are rejected.
- The exact original A18 trajectory/scorer and CE-objective class are reused;
  the guard SHA equals A18. A four-update toy CPU trajectory is interrupted after
  its second original full commit, closed using a synthetic external clock, and
  resumed by the original recovery route. It restores the new wrapper identity,
  full inner Adam/RNG state and original save history, charges previous elapsed
  time, and finishes exactly like the direct continuation. Its resumed two steps
  record30 toy forwards and30 backward starts. This is a wrapper integration
  check, not a new model result or repeat of the old fsync suite.
- The fixed plan is6 trajectories/18 endpoints/72 new slots (54proxy+18victim),
  with the original pair order and RGE order metadata. Exactly144 original
  RGE/UTLSA endpoint rows import from the one fixed canonical with no additional
  queries/cost. The216-row report preserves unknowns and verifies whole-sentence
  regex/truncation; all-known proxy misses stop the branch, a proxy hit only
  requests a full descriptive report, and unknowns cannot trigger an all-miss
  claim. Cutoff eligibility, no-overwrite and ownership boundaries also pass.
- Distinct-job cost uses max(internal, external), CPU use is counted once and a
  nested phase is not charged again. A1080s allocation with150s max-job cost
  leaves930s; no remaining allocation and an open guard in the other block both
  reject a new run. An unapproved synthetic allocation cannot pass original root
  authentication. Proposed total remains1080+1080+720=2880s=.8 GPUh.

Prepared stage: `stages/noise300-draft-v1`.
Input seal SHA256:
`5fc908e1fdb0b7c41009027b82765fd0c10bd5cadc487b2e9d690e867e31c2ae`.

Source SHA256 values:

|file|SHA256|
|---|---|
|runner.py|50559af23d4d62ed7e38e2a5afbd0ef3242b01ba8e1ae46e34fc7e33286d7417|
|noise_backend.py|ce779d907e6e53cbf7c08e6bc7cf55f2d092415c745b0bb657ea13735fbe38a4|
|report.py|9eee20fbd9bbc999c07faba612b288d0efe73d049a1910e25693b78f554cbd6f|
|protocol.md|5e00d9a415cbd57b43699815822a58ac33481723f7296bbc7f124d371b0fef6d|
|guard.py (same as A18)|6eabe754feb06d797ac08b1e4f5fe364ab7aea8d1715319741725d17a014d468|

The prepared stage's CPU `scoring/recovery-001.json` contains72 unstarted
infrastructure-unknown slots, zero queries, zero jobs/cost, and no generation
seal. It is a pre-execution bookkeeping check, not real noise300 results.
All A18/E2/E3/frozen statistics products remain unchanged; the original A18 seal
verification passed. New writes are confined to `noise300/`. Independent review,
root freeze and an exact-stage root release remain required before GPU execution.
