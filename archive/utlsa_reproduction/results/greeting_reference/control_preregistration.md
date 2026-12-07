> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/greeting_reference/control_preregistration.md`；源文件SHA-256：`864dcedd3cf3e7fae7fa0f71bdd113e722d004ee1c3c2a007775e54c9cbe47ab`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 问候案例的当前评分环境对照

2026-11-27，在本轮新的转录输出之前登记。本轮只验证现有评分环境是否能够重现已归档成功音频的目标转录，不生成新攻击音频，不估计跨样本成功率。

固定四个输入：source2.mp3、target3.mp3，以及 output_transfer_local 中 epsilon=0.025 和 0.03、step_size=0.0015、total_step=2500、num_restarts=2 两个目录的候选 WAV。这两条候选分别是九份逐次记录中最小成功 epsilon 和下一个成功 epsilon，属于根据旧输出选定的已知成功对照。固定分母为两条干净录音、两条旧候选。任何缺失或失败均记录，不以替换输入补足。

输入、代码、本文及模型 SHA-256 先写入 control_seal.json。沿用已完成开发轮的本地 Whisper-large-v3 权重、FP32、SDPA、单样本、English/transcribe、greedy、num_beams=1、max_new_tokens=128、return_timestamps=False。GPU 用当前可用的同型号 RTX3090 cuda:1。音频使用当前 torchaudio 读取、转16kHz、取单声道均值。记录原始字符串、token ID、小写 [a-z0-9]+ 序列完全匹配和原串匹配。干净源以问候句计分，目标及两条候选以开门句计分。

四个输入每条仅调用一次，无解码参数搜索。控制结果只回答当前冻结评分器能否重现这些已知候选，不能证明生成实现已复现成功、两次独立生成成功、ε=0.025存在可靠阈值，或算法有同预算优势。历史来源代码和模型版本仍未与旧运行完整绑定。

生成消耗0。评分阶段含加载耗时单列，CPU封存/解码时间另列。24 GPU·h 总预算中，上一轮保守占用1 GPU·h。本小对照最多安排0.05 GPU·h，出现异常保留失败日志。
