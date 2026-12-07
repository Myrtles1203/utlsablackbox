> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/independent_optimization_assessment_v2.md`；源文件SHA-256：`9d8280abd278b55fe1241f7ba9b95e3e79b1257db5f2b603494033cbf7e76606`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Independent CPU review of optimization assessment v2

Reviewer `/root/a9_review`, read-only; root records returned findings. No GPU, model inference or modification of old run evidence. No material measurement/formula issue.

Verified all 16 assessment artifact hashes, recomputed all six late-update/path/projection summaries and 12 aggregate component groups, and checked 36 raw first/last checkpoints plus six gradient logs. Two exact CPU component/noise replays (sigma=.001 greeting middle CTC and sigma=0 dev00 middle Whisper) reproduce the estimates. Counts are 2761 completed outer updates, 180 sampled component points and 108 recoverable gradient vectors.

Late update medians are 1.9656173e-5–2.5258488e-5 RMS. Late first-proxy projection norm retention medians are at least .9999618103. The pilot's alpha times mean-gradient RMS equals .0025 before eta=.5; nominal post-eta displacement .00125 is 49.49–63.59 times the late medians. This comparison is descriptive and does not establish the counterfactual effect of a larger step. The remaining projected proxy gradients are not inverted; sparse component directions have CPU/GPU and accumulation uncertainty.

One P3 wording correction was requested: the report says no existing artifacts were “used,” although it reads archived artifacts. Correct to existing artifacts were used read-only and not modified. Raw numbers and interpretation are unchanged; old report/seal should be retained if refreshed.

One bounded follow-up at rho=.0025, derived from the prior pilot's .1*epsilon target rather than victim outputs, could be useful on both retained greeting/dev00 seed0 inputs with proxy-only final decoding. Per-proxy gradient normalization changes both waveform step scale and relative proxy weighting; it is not a clean overall-step-size intervention. Rho controls raw inner RMS; projection, eta and directional averaging can make actual outer RMS much smaller. Retain exact sigma0 initial/objective/history/final-only comparators, all four proxy outputs and failures, actual update/cost/projection measures. No victim queries, parameter grid or automatic retry.

Root has not released a new GPU experiment based on this review. Failure would weaken this specific normalization rule as sufficient, not universally rule out scale mismatch. Any success would concern the local adaptation and would not establish original-author performance or UTLSA superiority.
