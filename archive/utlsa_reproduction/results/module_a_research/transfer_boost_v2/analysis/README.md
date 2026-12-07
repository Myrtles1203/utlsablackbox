> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/transfer_boost_v2/analysis/README.md`；源文件SHA-256：`a558d7e9458e733471701a4cc18b4f16d081bbacb0b6044389c7221545890a76`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

标准库CPU分析器，只读已闭合all-six-v1：12候选、48正式读出。复用v1分析的Reader、native ByteLevel解码、ASCII词序exact、严格原串exact、编辑距离WER及raw/canonical对齐函数，导入前校验v1源码SHA；不改原core、wrapper、stage或预算。

首次交付命令（在transfer_boost_v2下）：

```bash
python -B analysis/analyze.py --out analysis/reports/all-six-final-v1 --report results_report.md
```

重算必须指定新输出目录，已存在目录/报告均拒覆盖：

```bash
python -B analysis/analyze.py --out analysis/reports/recompute-001
```

metrics.json保留48条原文/token/独立指标、24条A23原2000读出、16条v1对照、24条旧target-clean、源目标SHA、12snapshot/commit/setup/实际K及逐job成本。slots.csv逐行对照A23与可用的v1；branches.csv列出所有SNR/L∞、累计及本job新增更新、已有v1配方时间和完整ACK；另有model_summary.csv、jobs.csv、中文results_report.md、独立analysis_cpu_cost.json和输出SHA索引。

固定每ε N6、三proxy及一victim。02/05从v1同ε完整末态继续，其他四对从A23原2000态开始。所有配方从A23计最多追加2000更新/1500秒，但实际四条未达4000；不能称固定4000同成本比较。v1 N2变化只在相同02/05作配对，不直接比较v1 N2与v2 N6比例；两个幅度不增加pair分母，不按pair选择最佳幅度合并。

唯一新job取max(external,internal)一次。v1生成1985.257025692秒是已付额度抵扣，A23/v1/clean引用均0新增收费/查询/N；v1成本另列以展示累计资源，不重计到v2。CPU单列，加载/保存/未保存尾部收费，共享评分不无依据摊到每方法。当前预算余额仍由root负责，本脚本不读写总账。

实际model_calls封存记录核得K=114/128/123/138/171/202；pairs.loss_window复制的union K=147/128/327/285/579/567未被runtime使用。报告记录该描述差异，不修改封存输入。SNR/L∞使用snapshot元数据而非重读音频计算。只读JSON/JSONL和tokenizer，不读取PT/WAV/FLAC/权重，不加载torch/transformers，不发新模型请求。

仅四个新内存fixture：48格/N6矩阵及缺失重复拒绝、v1 import-step与先前额度、三proxy联合与四模型共同命中区别、六对四格计数。已通过的v1核心测试未重跑。

```bash
cd analysis
python -B -m unittest -v test_analyze.py
```
