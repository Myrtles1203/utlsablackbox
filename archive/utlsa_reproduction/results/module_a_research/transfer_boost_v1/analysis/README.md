> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_boost_v1/analysis/README.md`；源文件SHA-256：`d367b8db1c568e2bf7ee66d478f79cb521860e2c1af677312a59d3d94ab29b41`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

`analyze.py`是只读标准库分析器，绑定已闭合wave1-v1的四候选、16读出、A23原2000对照和旧target-clean。原生token IDs按封存tokenizer.json的ByteLevel词表解码，独立重算ASCII词序整句exact、严格原串exact及Levenshtein目标WER。读取封存snapshot中的步数/L∞/SNR，不打开音频、PT或模型权重。

首次实际交付命令（已存在的输出会拒绝覆盖）：

```bash
python -B analysis/analyze.py --out analysis/reports/wave1-final-v1 --report results_report.md
```

重算时指定新的目录，不再次传入已存在的根报告：

```bash
python -B analysis/analyze.py --out analysis/reports/recompute-001
```

每次新输出包括metrics.json、slots.csv（16原文/tokens/独立指标/A23对照）、branches.csv、model_summary.csv、jobs.csv、中文results_report.md、analysis_cpu_cost.json和output_sha256.json。metrics保留全部读取文件SHA；候选音频/PT的SHA仅核对封存及commit声明，未重新读取大文件。所有正式读出固定N2/ε，不把四分支当成四个独立pair。

成本取每个唯一job的max(external,internal)一次，四生成与一共享评分分开，独立smoke另列；不把加载/共享评分精确摊到方法，不重复收A23/clean费用，不改预算。binding中的21.83/30、14.64/23及v2授权仅复制父任务说明，非本脚本生成或修改的预算账本。

六个小fixture检查原生ByteLevel字节/空格、exact与插入WER、canonical不能隐藏raw complete、身份/重复拒绝、未开始查询不计收费、拒读PT和exclusive输出。CPU实际分析还核对4×4 slot identity、原2000状态/候选来源、四份snapshot/commit、真实target K128/171及五job成本。

```bash
cd analysis
python -B -m unittest -v test_analyze.py
```

pairs.json中loss_window是沿用primary的描述，05写有union K579；封存target setup调用记录实为171，runtime沿用原target-prefix。本分析明确记录差异，不修改冻结输入或执行代码。
