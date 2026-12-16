# UTLSA 音频定向转录研究

**2026-12-16 更新**　[三项消融实验的详细设置](docs/ablation_design.md) · 六个对照条件、配对统计与判定规则。第一轮历史差异仅支持配置比较，单代理对照仍待补齐。

**2026-12-15 更新**　[结果与证据边界](docs/evidence_summary.md) · [完整统计归档](results/2026-12-15/README.md) · [跨数据集 CSV](results/2026-12-15/comparison.csv) · [当前研究方案](docs/research_plan_method_focus.md)

**在两套各 100 个请求的英语语音面板上，UTLSA 在 Whisper large-v3 上的整句命中率均高于本研究的 ZQ 适配版。** LibriSpeech 同轮比较相差 49 个百分点，VCTK 预算内检查点补评相差 54 个百分点。两组比较中，UTLSA 的平均信噪比也更低。当前证据能说明这两批请求上的迁移表现和质量代价，尚不能确定相同音质下的差距。

![同批请求上 UTLSA 和 ZQ 适配版的代理联合命中率、受测整句命中率与平均信噪比](results/2026-12-15/overview.svg)

## 哪些数字可以直接比较

| 数据及计分口径 | UTLSA | ZQ 适配版 | ARO 适配版 | 如何解读 |
|---|---:|---:|---:|---|
| LibriSpeech dev-clean | **67/100** | 18/100 | 7/100 | UTLSA 和 ZQ 同在第二轮，ARO 为第三轮参照 |
| VCTK 原严格计时 | 76 命中，10 未知 | 26 命中，6 未知 | 30 命中，6 未知 | 各 100 条，超时项保留未知，原预登记判定为证据不足 |
| VCTK 已保存检查点补评 | **83/100** | 29/100 | 31/100 | 同批请求的事后补充分析，large-v3 无未知 |

VCTK 共有 22 项在包含收尾的计时下超时。逐一核对后，全部 300 条封存波形均与时限内最后一个合格检查点一致。补评只补做四个模型的 88 次转录，没有新增候选或更换请求。两行 VCTK 使用同一批数据。[查看时间与分母核对](results/2026-12-15/vctk/large_v3.csv)

**代理与受测模型的排名发生反转。** 以 base、small 和 medium 同时命中为准，LibriSpeech 的 UTLSA 和 ZQ 分别为 8% 和 99%，VCTK 补评为 39% 和 98%。单看三个代理的联合命中率，无法解释受测模型上的排名。两套语料中各有一个固定目标组由 ZQ 领先。[逐目标结果](results/2026-12-15/target_groups.csv)

**只读引文任务中也观察到差距。** 在同一批 LibriSpeech 归档转录上，干净输入、UTLSA、ZQ 分别产生 0、69、19 次目标错引，每组分母为 100。文本一致性检查只拦下 1 次，与同覆盖率随机确认的期望相同。该任务只记录检索和引用决策。[只读任务与防护](results/2026-12-15/replay/cascade.csv)

## 归档导航

| 内容 | 入口 |
|---|---|
| 跨数据集比较、分母、统计区间、音质和反例 | [证据汇总](docs/evidence_summary.md) · [数据字典与表格](results/2026-12-15/README.md) |
| LibriSpeech 三轮，9 种方法、10 组执行、4,000 项读出 | [原统计说明](docs/module_a_results.md) · [原结果目录](results/README.md) |
| 早期案例、开发结果、历史标签和普通语音机制验证 | [早期证据与负结果](docs/earlier_evidence.md) |
| 以方法为主的研究方案 | [方案原文](docs/research_plan_method_focus.md) |
| 旧版智能体主线及扩展设计 | [原研究主线](docs/research_narrative.md) · [原 B/C 设计](docs/modules_b_c_design.md) · [上一版仓库](https://github.com/Myrtles1203/utlsablackbox/tree/ed9c268bcdcde9d36e85d8ba0789c71acf42c16e) |

历史文档按制定时的进度保留。当前已完成跨数据集读出、音质审计、只读任务和一致性检查。有效帧的独立因果贡献、相同音质下的比较和跨模型架构的泛化仍待验证。

## 本地复核

在仓库根目录运行以下命令。只需 Python 3.10 以上版本及标准库，无需下载模型或语音。

```bash
python3 -B scripts/check_results.py
python3 -B scripts/check_snapshot.py
```

第一条命令核对仓库文件摘要并从 LibriSpeech 公开转录复算。第二条核对 VCTK 两套统计口径及只读任务、音质的配对数据。这里的命中仅表示 ASR 整句词元匹配，不代表发生现实动作。
