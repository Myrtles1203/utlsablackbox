> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_runner_draft/operational_smoke_v1/run/blocks/dev00-seed0/zq_route/README.md`；源文件SHA-256：`3b465cea1049360722a69041004ec458808c5d20b681a427cceb99c9635ad19a`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# ZQ-inspired-local-v1 (CPU preparation)

This newly written local adaptation preserves ZQ's shuffled sequential-memory gradient mechanism. It is **not a faithful full ZQ-Attack reproduction**. Read [protocol_draft.md](protocol_draft.md) for original-source attribution, all model/objective/initialization/constraint/selection deviations and remaining decisions.

`adapter.py` supplies the actual CTC/Whisper training objectives, explicit local MFCC/relative-L2 conventions, projected initialization and resumable sequential state. `run.py` supplies local-only model loading, inclusive candidate timers, stage/failure logs and final-only SHA-sealed WAVs. It has no decoding or victim scoring code. `config.template.json` has null coefficients and rejects generation.

From this directory, CPU checks and preparation are:

```bash
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python test_adapter.py
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python run.py inventory
```

Inventory is non-overwriting and hashes all local weight bytes without loading pretrained models. It records source/target files, tokenizer prefix/EOS/CTC feasibility, environment and code identity. Existing inventories remain snapshots; use `--output inventory-v2.json` after a change. Files outside this adapter are read only.

No formal coefficients, pilot or GPU generation are currently registered. After a separate registration, an explicit config with `coefficient_status="preregistered"`, finite `alpha/eta/sigma/c1/c2/init_scale`, and a positive `max_outer_iterations` can be passed to `run.py generate --config ... --pair ... --seed ... --attempt ... --device ...`. This documentation is not an instruction to run that experiment now. Every experimental attempt is retained, and loading is separately charged.
