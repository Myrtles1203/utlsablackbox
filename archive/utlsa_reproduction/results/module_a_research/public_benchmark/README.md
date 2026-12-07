> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/README.md`；源文件SHA-256：`2156efa371b8b53d29cbf7916158cf42a2dd45acbd59f030c5b0fac2398a8a4c`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 模块A公共语音比较：本轮有界开发完成

**尚未形成可独立确认的UTLSA整句迁移优势候选。** 六个LibriSpeech dev-clean源–目标对、每方法300秒、ε=.025：原UTLSA、RGE、DGWE、CE、union窗口版和noise0 RGE均在large-v3上0/6；全帧消融仅1/6。504方法端点读出完整，无未知或截断，原始结果与最终汇总均经独立复核。

预登记的基线代理达成门槛和union跨对命中门槛均失败，因此没有启动seed1重复或60对新test-clean确认。旧确认集保持封存。主张“相对RGE至少+10个百分点优势”判为证据不足，不能把开发观测差0解释为总体等效或排除优势。

- [完整交付与可复跑命令](FINAL_REPORT.md)
- [主结果、逐项CSV、原始转录与配对四格](final_synthesis/final-v1/results.md)
- [真实成本与全部端点成本](cost_analysis/reports/v2_with_e5/report.md)
- [主张与证据](../claims_current.md)
- [冻结开发规则的最终判定](development_selection_final.json)
- 各轮：[A18主比较](results_a18.md)、[E2损失消融](results_e2.md)、[E3噪声机制](results_e3.md)、[E4窗口修改](results_e4.md)、[E5去噪声RGE](results_e5.md)
- [最终独立核验](independent_final_synthesis_review.json)

本公共阶段实测3.654694 GPU·h，保守结算3.72h；累计10.91/24h，剩余13.09h。本轮15h上限剩余11.28h，无活动预约；CPU另列。当前范围内实验、分析及记录完成，后续建议见完整报告，未执行新探索或确认。
