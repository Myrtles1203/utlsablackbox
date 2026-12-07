> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement/DIFFERENCES.md`；源文件SHA-256：`1aaad63aa23d1694e7251d1299d49267b635443da53f1f292239adad0b9f4ec5`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Differences from reviewed phase2 comparison v2

Original source standby: `c02e5ce5dc1251038dd50fda568a20a13c9cd0449c75d484fb4658ee07c5876d`.
Exact original paths and five file hashes are recorded in source_provenance.json.

| File | Supplement change |
|---|---|
| runner.py | Byte-identical: launch/auth, cutoffs, slots, recovery, score/seal logic. |
| runtime.py | Byte-identical: original adapters, state/RNG restoration, deadlines, ACK/save eligibility and failures. |
| guard.py | Byte-identical: independent hard cap and parent/children CPU accounting. |
| shared.py | Owned directory/version; allowed methods full_frame/ce_sum; exploratory reference comparisons; no RGE requirement;288-slot/12-job manifest; scoring proposal720s. |
| cpu_prepare.py | Scoring cap720s; keep optimizer import pointers only for registered loss arms; bind source provenance and original code SHAs. Same input/state/WAV/tau checks run only after later root actual-prepare instruction. |
| protocol/README/test_scope | New supplement instructions and one tmpfs test only for changed scope/auth/count/cap logic. |

No original files or module globals change. Same frozen backend dispatcher calls
original E2 LossAdapter/Objectives and original A15 optimizer update. No algorithm,
loss weight, projection, private RNG, initialization or hyperparameter changes.
No primary RGE optimizer/result is rerun or imported as a new supplement method.

All-three-method proposal:72 cells/288 new reads; UTLSA96, full_frame96, ce_sum96.
The two standalone reference comparisons are UTLSA/full_frame and UTLSA/ce_sum.
They do not replace the primary RGE comparison, apply a formal threshold gate,
compute population CIs or authorize confirmation. A later smaller actual scope
requires explicit freeze/review; this draft prepares no real stage.

Precise generation cap18386.361695806845s (5.107322693280GPUh), score<=720s
(0.2GPUh), combined5.307322693280GPUh. These exclude any deliberate root margin
policy and are not reservations or measured expense. Root must first settle the
primary costs and confirm actual remaining stage/global budget.
