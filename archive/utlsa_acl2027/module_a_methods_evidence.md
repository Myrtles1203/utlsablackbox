> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_acl2027/module_a_methods_evidence.md`；源文件SHA-256：`2e9d7ef1a1407675c3ad3273eb53878aace940500852deb08556e4340d5d21de`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A节方法底稿的证据范围

2026-11-28。正文为module_a_methods_draft.md，只写已实现的方法与已冻结公共dev协议，不含未完成的比较结果或确认结论。正式A节结果须待真实输出及独立复核后补写。首轮公共dev仍运行，不能把264计划槽位写成已完成264读出。

| 正文内容 | 原始依据 | 不支持的主张 |
|---|---|---|
| 输入、访问权限与封存 | public_benchmark/protocol.md、runner/stages/dev-v1/input_seal.json、root_formal_release.json | 全研究零受测反馈，现实设备动作 |
| 前端、余弦、K与优化 | utlsa_reproduction/attack.py；A15 experiment.py::update；A18 backend.py；封存config.json | 有效帧即VAD、encoder计算截短、当前组合已证明新颖 |
| RGE/DGWE适配细节 | rge_adapter/adapter.py、protocol.md、固定作者commit 41ef4d5d9310eb20a2cf40b8347b2b20f3264d97和7份原件；independent_adapter_analysis_review.json | 原异构系统逐操作复现、优于原文方法、以共享Whisper消除所有信息差 |
| 公共dev输入 | data/manifest.json、pre_acquisition_lock、independent_data_review.json | 源长度效应、目标说话人泛化、未见test确认 |
| 预算/提交/失败/读出 | runner.py、artifacts.py、guard.py；独立CPU和实际smoke审查 | 已完成正式GPU矩阵、同更新数等同成本、相同Linf等同听感 |
| 指标和统计单位 | analysis/analyze_dev.py、protocol.md | 六对开发足以证明+10pp总体优势 |

文献Guo正式页面已再次核对标题、4作者、2023/6/44及DOI；方法归属还依据此前独立核读的一手原文和作者固定源码，不由模型记忆补齐。OpenSLR本次网页请求超时，使用已归档data/openslr_resource_page.html及语料内README/LICENSE核对，不将访问失败误称已读取新网页。正文只有两项引用，相关方法综述仍在baseline_sources/public_benchmark_proposal中，本稿不重复扩展。

此底稿采用paper-writer的证据约束。未触碰生成代码、封存协议或输入。全文结果、确认判读和最终A节结论尚未完成。
