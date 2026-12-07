> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/A23_REPRODUCE.md`；源文件SHA-256：`69b026c480db9527614d0a53434061f69658f5337a84c89ee1b72afddbfe19fc`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A23 CPU原始结果复算

这些命令不调用GPU，不改候选或原报告。输出目录必须不存在；再次运行需改为另一个新目录。固定canonical与candidate摘要，不能用“latest”替换。

```bash
cd $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time2000_analysis
$WORKSPACE/TriShardBench/.venv/bin/python3 -B driver.py analyze --out reports/recompute-primary-001 --canonical $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time2000_comparison/stages/primary-rge-v1/scoring/recovery-004.json --canonical-sha256 56772c80722017d565853d29006d3960dd15de26f7153c76feb3b721d49c83c8 --candidate-seal-sha256 51e045a5e7db5919bd8efcbb1a5de06d20011cb3aade4ec5f626c369620ad3ef

cd $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement_analysis
$WORKSPACE/TriShardBench/.venv/bin/python3 -B driver.py analyze --out reports/recompute-supplement-001 --canonical $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement/stages/supplement-dev-v1/scoring/recovery-004.json --canonical-sha256 0e5d3d94f235d74fcf65a1b656f1b37c753be2e64abe6357949ebde18e2b555d --candidate-seal-sha256 3bd71bf9b8e9fd96543a2e71b4ea9aa2a1ee6982aa71b234875a3b6c7b879da2 --root-cost-context $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/A23_budget_final_gpu_closed.json --root-cost-context-sha256 3f255a60c6e4daf6f9d5d2bd857abac544a7e5ec4692a40f235e8391afb2847b
```

生成命令和实际版本分别见 `time_matched_2000/operational/`、`anchor_extension/operational/`、`time2000_comparison/operational/` 与 `time2000_supplement/operational/`。各release/输入封存/模型SHA/原始state完整保留。现有GPU任务已闭合，不能把旧release当成新的额外预算；不覆盖stage，不把重新生成计为零费用。
