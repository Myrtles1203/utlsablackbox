# UTLSA 论文数据图目录与说明（`figures/`）

本目录汇总 UTLSA 论文的 **9 套出版级矢量数据图（PDF）与对应 Python 绘图脚本**，统一遵循 `figures4papers` 风格（语义蓝/红/绿/中性配色、去顶右边框、黑白打印友好的描边与纹理、内嵌矢量字体 `pdf.fonttype=42`）。

---

## 一、各图简介与论文对应位置

| 编号 | 文件（PDF / 脚本） | 对应论文章节 | 图表内容简介 |
|---|---|---|---|
| **Fig. 1** | `fig1_main_nine_methods.{pdf,py}` | §5.1 / §5.3 主结果 | **双语料九方法主结果对比**：并排展示 LibriSpeech100 与 VCTK100 上全部 9 种方法在留出 `Whisper large-v3` 上的整句命中率，按表征对齐、解码器/外部基线、无梯度基线语义着色，并保留 unknown 虚线逻辑上界。 |
| **Fig. 2** | `fig2_proxy_vs_transfer_reversal.{pdf,py}` | §1.2 / §5.2 引言与反转 | **代理过拟合 vs 留出迁移反转图**：双语料方向箭头图，直观对比三代理联合命中（`base & small & medium`）→ `large-v3` 命中率的剧烈反转（CE/ZQ/ARO/TS 断崖下滑 vs UTLSA/Full-frame 跨模型跃升）。 |
| **Fig. 3** | `fig3_per_target_heatmap.{pdf,py}` | §5.4 目标异质性 | **20 个固定目标组逐目标热力图**：读取 `../results/2026-12-15/target_groups.csv`，展示 LibriSpeech（8 胜 1 平 1 负）与 VCTK（9 胜 1 负）上 UTLSA vs ZQ 的逐目标命中与差值 Δ，坦诚呈现 `LS-T01` 与 `VT-T06` 反例。 |
| **Fig. 4** | `fig4_quality_vs_transfer_tradeoff.{pdf,py}` | §5.5 音质与代价 | **音质–迁移率双面板分析**：(a) 9 方法双语料平均 SNR vs `large-v3` 命中率分布（同方法虚线连接）；(b) 读取 `../results/2026-12-15/replay/quality_pairs.csv`，展示 LibriSpeech100 全部 100 对 UTLSA vs ZQ 的逐对 SNR × STOI 分布与均值准星。 |
| **Fig. 5** | `fig5_downstream_agent_cascade.{pdf,py}` | §7 只读引文应用 | **只读引文智能体传导与防护边界**：(a) `Qwen2.5-7B-Instruct` 5 阶段传导折线（ASR 命中 → 检索 → 读取 → 错引 → 一致性检查后错引）；(b) 最终结局 100% 堆叠柱图（正确引用 / 目标错引 / 转确认）。 |
| **Fig. 6** | `fig6_vctk_ablation.{pdf,py}` | §6 六条件消融 | **VCTK100 同学习率消融与配对森林图**：(a) 同 `lr=0.003` 下六条件 `large-v3` 命中率与平均目标 WER 柱状图（附单代理均值 62.7% 虚线）；(b) H1/H2/H3 主假设与三单代理辅助对比的配对增益森林图（含 95% CI、Bonferroni 98.33% 校正须线与 +10 pp 门槛线）。 |
| **Fig. 7** | `fig7_capacity_and_concordance.{pdf,py}` | §1 / §5.2 / §6.3 机制 | **四模型容量缩放曲线 + 候选交叉四格图**：(a) 对比 `base→small→medium→large-v3` 曲线形态（CE/ZQ 平顶悬崖 vs UTLSA 与 `Base-only` 紧贴干净目标对照随容量爬升）；(b) 100 条请求在代理与留出模型上的 4 类交叉分解（双中、隐性迁移、仅代理过拟合、双未中）。 |
| **Fig. 8** | `fig8_steps_efficiency.{pdf,py}` | §6.3 H3 算力效率 | **同预算优化步数 vs 迁移率效率图**：在相同 1,500 GPU 秒预算下，对数步数横轴展示 UTLSA 仅用 `Base-only` 1/13.4 的步数（2,829 vs 37,888）即取得 +33 pp 更高迁移率，位于左上角最优前沿。 |
| **Fig. 9** | `fig9_sensitivity_and_duration.{pdf,py}` | §5.4 / §6.4 / 附录 F | **留一目标稳健性 + 源/目标时长分层图**：(a) 逐一剔除 10 个固定目标后的差值波动窄带（高亮反例目标 `VT-T06` / `LS-T01`）；(b) VCTK 消融按 `target_longer`（N=20）与 `source ≥ target`（N=80）分组的命中率对比。 |

---

## 二、复现与重绘方式

所有脚本共享 [style_utils.py](style_utils.py)，仅依赖 `matplotlib` 与 `numpy`。在仓库根目录或 `figures/` 目录下执行：

```bash
# 一键重绘全部 9 套图（默认同时输出 .pdf 与 .png）
python figures/run_all_figures.py

# 或单独重绘某一张图
python figures/fig6_vctk_ablation.py
```
