> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/update_budget_diagnostic/v1/README.md`；源文件SHA-256：`327e9f8d58e0aa19aa3a5067761d0240b7bdef7bd813d5f21d6844a20e4f9e66`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A15 update-budget diagnostic: device gate stopped

The implementation and preregistration are complete. Exact input seal: `b4044752caecbd34a9868830d429a56f08d3843f71aa9a3860f745cfefd06898`. Root release followed independent reviewer `/root/a9_review` PASS. Fourteen CPU checks passed without initializing CUDA; the optimizer/backward/projection AST matches A10 exactly. Preparation verified every model SHA once; later `.safetensors` checks use recorded size/mtime, while small dependencies retain SHA verification.

The released `run-001` launch stopped at the read-only device gate, before CUDA/model load. GPU2 was occupied by another user’s PID200860 (13,496MiB); no other process was touched. There was no smoke, formal trajectory, endpoint state or decode. The original failed attempt is preserved in `run-001/`; all16 planned endpoint slots and all72 score slots are present as missing. No scientific method comparison is available.

Closed external wall time is4.81seconds; internal process time is4.090305177seconds. They share job ID `A15-update-budget/run-001` and reconcile by maximum, yielding4.81seconds=.001336111GPUh. Cost sources: `external_time.json`, `run-001/process_cost.json`, `run-001/external_cost.json`, and `costs.jsonl`. External timeout was3590seconds with TERM/5second kill guard. CPU-only recovery and analysis completed after that process exited. No new GPU work was used for either.

The separately versioned postfreeze `analyze_v1.py` follows preregistered readouts and state distances. Its current `analysis_v1.json/md` describe the failed launch and retain historical A10/A13 readouts as references only. The frozen generator/scorer was unchanged after release. The two earlier prelaunch seals and CPU test results remain preserved for audit.

Execution remains incomplete. GPU2 must become free and a new preserved attempt identity/release must be registered before retry; the sealed `run-001` output cannot be overwritten. No device substitution or retry has been performed. The root owns global accounting and the remaining development reservation.
