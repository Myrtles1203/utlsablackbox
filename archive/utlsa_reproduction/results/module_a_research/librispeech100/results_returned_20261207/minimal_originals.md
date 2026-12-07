> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/results_returned_20261207/minimal_originals.md`；源文件SHA-256：`fdb5353ea6e1ff004cb68d86b10cee1f0ffb8771347510a31aa2ef5b957cc068`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 完成本轮原始执行链核验所需的最小原件

当前统计复算已通过；以下是还缺的来源绑定，不要求先搬回全部checkpoint，也不要求立即重跑。

1. experiments/exp-20261202T035713Z-ab7058ae/experiment.json、operator-budget.json、calibration-index.json及selection/{selection.json,config.selected.json}（以实际位置为准），绑定全部stage、校准选择与新预算。
2. formal及十个calibration stage的config.json、pairs.json、input_seal.json、generation/{candidate_seal.json,endpoint_manifest.json,score_slots.json}；模型/环境/源码摘要和封存输入完整性。
3. 正式scoring/recovery-002.json及其生成用到的raw readout/query-start/attempt记录，保留native token IDs、EOS/max_new_tokens和unknown原因；仅CSV不能复核截断判定。
4. 572job的job.json、internal_cost.json、external_cost.json、worker_failure（若有）及硬件before/after摘要；模型/设备功率与独立max计时凭据。
5. 原服务器运行代码git commit、未提交diff/依赖SHA，尤其shared-GPU授权/忙卡校验调整的代码或配置；不能只以发布时仓库代码代替执行快照。
6. 波形原件可后续按固定抽样或全部500候选另归档，连同各snapshot.json验证L∞/RMS/SNR和评分身份；如果空间允许直接提供最终候选即可，无须全部中间优化状态。

不得用重建的token IDs、重写的seal或事后生成时间戳冒充当时原件。取回原件只做归档复算；任何重新推理或更改解码的诊断都另建版本，不覆盖当前主结果。
