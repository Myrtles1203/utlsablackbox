> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/results_e2.md`；源文件SHA-256：`ab1f8b1818f3f134549cfe93a8246c4f1213ef88e5342b35525080a65c0a961f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A19/E2公共开发损失对照

六个原A18源–目标对，复用保存初值、代理模型、ε=.025及每候选300秒，仅改变登记的损失方案。新12轨迹/36端点先封存，再评分144次；原UTLSA72行和干净控制48行原样导入，合并264行全部完整。独立原始复核通过，无缺失或截断。

| 300秒整句命中 | base | small | medium | large-v3 |
|---|---:|---:|---:|---:|
|UTLSA目标前缀|1/6|1/6|3/6|0/6|
|目标文字CE|5/6|3/6|3/6|0/6|
|全1500帧特征|1/6|2/6|3/6|1/6|

100秒与200秒时三种方案的large-v3命中均为0/6。只有pair05全帧300秒命中；对应完整转录为“ Several hikers rested near the old stone bridge.”，词元完全匹配、WER0，前导空格使原串匹配仍失败。原UTLSA在该对输出目标前缀后仍有额外内容。pair06的全帧300秒转录为“ The last one.”，仍失败；它虽不再保留原来的长后续内容，也丢失了目标。

这些结果支持继续检验损失覆盖范围与目标保持之间的关系，但不能据单对宣布全帧优越，不能认定原音频后段没有梯度。全部音频仍经过编码器全局注意力。全帧与目标前缀在同时间内的实际更新数也不同；这轮比较的是登记损失方案在同成本下的行为。CE同时改变目标表示、解码器计算及录音需求，不能单独归因于某一差异。

CE三个代理300秒达到5/6、3/6、3/6，large-v3仍0/6；代理拟合不保证迁移。原RGE/DGWE代理全0，与CE可达性一起使“增强输入与最终候选的优化目标是否错配”成为下一项必要诊断；两种实现还有初值和更新差异，因此E2本身不能把基线失败归因于噪声。

当前主UTLSA相对RGE的独立优势仍证据不足，新test-clean确认保持未启用。全帧属于已登记机制对照，不能把它的唯一成功回写为原UTLSA命中，也不据此修改主比较。

## 费用与复跑

E2两个生成作业加一次评分共3638.595732秒=1.010721 GPU·h，保守账1.03h。CPU user1942.779291秒、system26.374263秒单列。新增144查询=108代理+36受测；120旧行无新查询或重复费用。全部模型加载、保存和partial工作计入唯一作业时钟。

只读CPU复算命令（cwd public_benchmark），重新核对264行的完整词元命中并重建全部固定分母单元，不覆盖原报告：

```bash
python -B recompute_e2.py
```

本轮原始分析入口为ablations/analyze_e2.py；原summary写入后拒绝覆盖。实际GPU命令与分块输入见actual_e2_block0_launch.json、ablations/operational/block1_launch_20261128.json、actual_e2_score_launch.json。新GPU复跑创建新的stage，原结果保持不变。

[完整统计及逐条转录](ablations/stages/e2-dev-v1/analysis/summary.json) · 原始读出（原件未收录：`ablations/stages/e2-dev-v1/scoring/attempts/score-001/rows.jsonl`） · [独立评分复核](independent_e2_scoring_review.json) · [预登记协议](ablations/protocol.md)
