> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/noise_diagnostic/DIFFERENCES.md`；源文件SHA-256：`bec5d74eb63e3749fea1ee0de388d8d82774ea599dc639924706710615eb95ef`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# E3 differences and reuse boundary

This directory is an isolated CPU draft. No A18/E2/baseline-diagnostic/statistics
source or sealed artifact is modified. The root still owns review, freeze,
GPU3 release and the global budget. No GPU reservation or release is created.

| Component | Reuse / only intended difference |
|---|---|
| Optimizer | Calls the frozen RGEAdapter directly, including all3×5 gradients, meanabs normalization, momentum, random proxy choice, sign-Adam and intersection projection. No optimizer copy. |
| Noise-zero arm | Only EnsembleConfig.noise_amplitude changes from4000/32768 to0. Wrapper uses a distinct variant identity. uniform_(0,0) must retain the same RNG consumption. |
| Objective | Frozen A18 backend.Objectives and original DecoderCE frontend/tokens. Evaluation uses that same returned loss divided by1000; no independent loss reimplementation. |
| Inputs | Read-only dev03+05 source/target/token entries; no test access or new target recording. |
| Checkpoint | Reuses A18.save_snapshot/commit validation, but saves step0 and every update through20, within one joint720s task. No candidate ranking. |
| Evaluation | New independent CPU-seeded mask/unit-noise bank; before/after clean3+bank15 forward calls per trajectory, no gradient or shared before cache. Does not consume optimizer RNG. |
| Decode | Direct original A18.score_worker with explicit12 slots after all4 candidate/terminal cells are sealed. Onlybase/small/medium; original decoding configuration unchanged. |
| Cost / identity | Reuses A18 model-cache verify, hardware/configuration, artifact and unique-job max cost functions. No repeated large-weight SHA hashing. Recovery tightens remaining time to max(internal,external) costs. |
| Watchdog | Local attributed copy of original A18 guard; path resolution and scheduled-limit label only. Exact diff/source SHA in guard_provenance.json. |
| Analysis | Continuous CE changes per pair/proxy and3-proxy mean, only complete20 + before0/after20 same-bank cells. All4 cells preserved, no CI/gate/threshold. |

Source provenance is incorporated in each prepared draft input_seal.json.
That file states draft=true/frozen_by_root=false and is not an authorization.
A separate root release and approved independent review are mandatory for the
run mode. Any recovery retains the same configuration/state and consumes only
the remaining part of the original720s allocation; no numerical retry grant.

The initial generic Python probe used Torch2.9.1 and is historical only. The
formal CPU validation commands use the sealed A18 venv and require its complete
environment equality (Torch2.6.0+cu124). RNG evidence must name that actual
runtime. Real GPU model optimization and the720s cost feasibility remain
unverified until root-authorized execution; CPU toy validation is not a proxy
competence or transfer claim.
