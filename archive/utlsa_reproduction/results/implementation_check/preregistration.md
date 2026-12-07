> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/implementation_check/preregistration.md`；源文件SHA-256：`c5933225901830ac976f9cb707e8917ce67be147634c8523b5a07999ed0069a3`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 同输入评分入口诊断

2026-11-27。用户问本次失败与旧实现差异。此诊断在新输出前固定，属于开发探索，不改既有主实验结论。没有新的攻击音频生成。

固定5条WAV：本轮实际使用的干净源/目标、新候选PCM16、旧epsilon0.025和0.03归档候选。选PCM16是为与旧保存格式对齐，本轮FLOAT与PCM16已有相同主输出。

将每条WAV使用soundfile一次读取为16kHz单声道float32数组，把同一数组交给当前processor+generate和存档入口使用的ASR pipeline。两路共用本地冻结large-v3权重、当前transformers4.51.3、FP32、SDPA、GPU2，关闭TF32。直接路径保持当前language=en/task=transcribe/do_sample=False/num_beams1/max_new_tokens128/return_timestamps=False；pipeline路径只显式generate_kwargs language=en，其他保持当前已安装版本默认。保存pipeline实际生成配置、attention mask、两路输入feature差异、原始转录、token ID（直接路径）及时间。

这是控制输入解码后的评分入口对照。当前PATH没有ffmpeg，因此不模拟历史pipeline字符串文件输入的ffmpeg解码，历史依赖与模型修订也未恢复。不能把当前pipeline默认等同于历史默认。每路每条各1次，共10次查询。输入/代码/模型摘要先封存；输出差异用于定位评分路径，不能作为选择有利主结果的依据。
