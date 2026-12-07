> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/analysis/README.md`；源文件SHA-256：`2f8fba5ccc6b5ed06a6d916c9e8fadccba13c5a25ff633d495a2dbe5232632fb`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 公共开发独立分析

分析只用Python标准库，不导入攻击或评分实现。主输入是固定六对data/manifest.json与runner CPU recover产生的scoring/recovery-NNN.json；必须保留全部264计划槽位。

复跑（在本目录）：

```bash
python -m unittest -v test_analysis.py
python analyze_dev.py --manifest ../data/manifest.json --canonical ../runner/stages/dev-v1/scoring/recovery-NNN.json --out ../runner/stages/dev-v1/analysis_v1
```

NNN在实际评分闭合后由runner给出，不指向不存在的已完成结果。当前10项CPU测试与独立review通过。脚本独立核对216端点+48控制的科学身份、完整分母、截止时间/正更新数、目标映射和词序/原串/WER。所有未解基础设施缺失保留为未知，配对上下界按全部六对计算。开发推进仅使用300秒UTLSA与RGE的合规候选，100/200秒与DGWE不触发选择。

不对六个固定探索样本声称总体置信区间或确认优势。即使触发两个旧dev对的seed1复跑，也仍为开发。真正的确认须单独冻结公共面板及说话人聚类分析入口。
