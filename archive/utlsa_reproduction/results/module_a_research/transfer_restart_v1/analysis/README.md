> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_restart_v1/analysis/README.md`；源文件SHA-256：`fd1a053120a76dd272578c00f875c22f0ef0be51d5a88d0fe3681781206ad1b5`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

本目录仅分析已闭合fresh seed1的24条正式读出。复用不可变v1/v2标准库helpers并核源码SHA，不修改core、wrapper、stage或预算。输出包含metrics.json、24行slots.csv、6行branches.csv、model_summary.csv、7job jobs.csv和中文报告。

首次实际命令（在transfer_restart_v1下）：

```bash
python -B analysis/analyze.py --out analysis/reports/seed1-final-v1 --report results_report.md
```

再次复算使用新目录，不覆盖现有输出或根报告：

```bash
python -B analysis/analyze.py --out analysis/reports/recompute-001
```

独立从封存tokenizer.json的ByteLevel词表解码native tokens，再复算ASCII词元整句exact、严格原串exact及目标编辑距离WER；核raw/canonical/query_start完整性，并以同N6对照A23原2000和v2同ε=.05。SNR/L∞使用snapshot元数据，状态/音频SHA仅核封存声明，不打开PT、音频或权重。真实K取model_calls的target setup记录，复制来的union描述不改变实际prefix目标。

固定N6，warm/fresh历史成本及累计步数不同，不能解释为seed-only因果或同总成本优势。七个唯一新job取max(external,internal)一次，旧引用0新增收费/查询/N；root给定结算28.51/30、21.32/23仅描述性复制，本脚本不读写全局账。六条均在4000更新前触及1500秒限制。

未添加或重跑旧core测试；实际分析运行即验证24条新native指标、同pair映射、候选及初态声明、真实K和七job闭合成本。首个CPU运行误以为selection_rule在input_seal.external_files内，KeyError发生在输出创建之前；修正为核已授权规则SHA与owner closure原键，未改变科学输入或结果。失败工具chunk881ec8；实际成功chunkbd91fc，0.632795秒，CPU user/system0.572305/0.059726，GPU/新模型请求均0。所有产物拒覆盖。
