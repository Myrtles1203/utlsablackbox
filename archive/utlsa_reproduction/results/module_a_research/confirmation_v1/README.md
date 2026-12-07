> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_v1/README.md`；源文件SHA-256：`2bb000b2f8beb8d63eaaf7523994b0b716cb5103225504a3e1ee653bf7ca92d7`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Confirmation v1 — CPU draft, undrawn and unreleased

The prospective primary comparison is masked UTLSA versus decoder CE, with the calibrated ZQ-inspired local adaptation descriptive only. Epsilon stays .025. The fixed 60-item synthetic frame will supply a single SRS of 48 pairs and 8 auxiliary seed repeats after the root freezes/reviews the protocol.

Read `preregistration.md` and `draft_settings.json`. The templates remain **UNFROZEN** with no selected IDs. `plan_builder.py` contains the exact future Python 3.12 RNG and deterministic full-panel device/method-order rules. It refuses a real draw without an exact pre-draw freeze and a separate root draw-only release; it never starts inference.

```bash
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python -m unittest -v test_plan_builder
PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES='' python plan_builder.py validate-draft
```

The first command uses synthetic IDs only. The second verifies the root-reviewed input inventory and source identities without sampling or model calls. `environment.json`, `identities.json` and `model_inventory.json` pin runtime/code/data/model provenance. Existing generic runner, analyzer, coefficients, input waveforms and parent files remain unchanged.

The frozen design will contain 160 generation cells and 1360 decode requests, with 55,800 total GPU-associated seconds reserved (15.5 hours); block/scoring allocations total 54,420 seconds. No GPU execution, real sample draw or final confirmation freeze is authorized by these drafts.
