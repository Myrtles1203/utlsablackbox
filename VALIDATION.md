# 移植验证记录（2026-12-01）

本包的验证使用CPU和合成fixture；本次打包没有运行新的GPU优化、Whisper推理或100例正式实验。旧研究预算没有增加费用。新服务器的八卡显存、吞吐与实际完成时间须由该服务器的运行日志确认。

## 已验证内容

- 随包100对输入与旧六对的文件/样本摘要、目标映射、说话人隔离和时长分层；data/INPUT_SHA256.json绑定129个数据文件。
- 前端、目标损失、Adam/投影及五方法状态恢复的CPU数值检查。原方法相关函数的AST/文件SHA归属与有意移植差异见utlsa_core/PROVENANCE.json；测试不读取旧工程。
- selector事务使用合成封存与转录，核验六对×十profile、平局、未知阻断和输入依赖摘要。
- 统计程序从原始字符串重新计分；CR2数值核对使用随包R参考fixture，不把退化或稀疏区间当作优势。
- 引擎和八卡启动器的CPU fixture覆盖授权、预算累计、同状态恢复、跨stage设备锁、方法顺序、统一封存后评分，以及正式未知/截断保留与校准未知阻断。
- 下载脚本的合成离线文件测试覆盖安装、复用及元数据损坏拒绝；未实际从网络下载四个大权重。

## 复跑

```bash
python scripts/verify_inputs.py
python -B -m unittest discover -s tests -v
python -B -m unittest engine.test_engine -v
```

测试环境为Python3.12.12、torch/torchaudio2.6.0+cu124、transformers4.51.3、numpy2.2.6、scipy1.15.3、soundfile0.13.1。依赖安装在独立验证目录，没有改写原研究环境。

启动器全流程fixture实际执行调度和恢复逻辑，但以合成engine/selector/analyzer子进程返回值隔离GPU；selector与analyzer另外有真实CPU单测。正式数值结果只能来自实际模型运行，不来自这些fixture。

## 最终结果

全部组件测试通过：analysis 15、core 14、selector 5、launcher 14、engine 29，共77项；根代理执行整体测试及最终组件/定向复跑，独立reviewer另行核验关键组件与两项故障回归。详情见[validation/CPU_REPORT.json](validation/CPU_REPORT.json)。

使用随包真实100对输入实际执行 `python -B -m engine prepare` 和 `verify`，产生500初态/分支、100 raw draw及10个目标的token登记；四模型47个文件（含实际大权重）重新计算完整SHA并通过。准备80.50秒wall、38.49秒CPU user、6.86秒system；verify通过。该stage明确为incumbent演练，不是校准选择后的正式面板，没有GPU job或ASR调用。

本机只用nvidia-smi观测四卡，cuda:4..7不可用状态也被如实记录；没有分配CUDA上下文或干预外部进程。新服务器必须重新prepare，以登记其八张卡的实际身份和环境。独立review最终未发现未解决的实质问题。

Git空白检查保留了原LibriSpeech说明文件和R参考fixture的原始格式；自研源码通过检查。
