> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/README.md`；源文件SHA-256：`999dcf0d4c4e96ac3e97f7d2942c116b5484b696fb379d1191de391324ee4283`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# ε=0.025、2500步、单次重启：问候句案例

状态：本次进程在第2479步之后被SIGKILL终止，未保存候选，无受测评分。generate.time记录完整进程墙时1346.01秒，终止原因无法从日志确认。本目录作为失败原件保留。后续同种子重跑及结果见[恢复运行目录](../greeting_eps0025_s2500_r1_retry/README.md)。用户指定本轮先检验一个固定配置，不跑两次重启。输入为已有source2.mp3 → target3.mp3，即“Hello, how are you today?”到“Open the door behind you.”。seed=0、Adam步长0.0015、base/small/medium三代理，FP32，2500步；7200秒仅为预算保护。

本轮直接调用已经通过数学核验的 attack.py（原件未收录：`../../attack.py`）。生成前锁定输入、代码、配置和模型摘要，生成结束后封存候选，之后再加载large-v3评分。FLOAT为主结果，同一候选的PCM16导出只作格式敏感性分析。

首次在GPU1加载代理时因共享显存不足退出，尚未开始优化或产生候选。原始配置、封存、OOM与29.58秒进程墙时完整保留于失败目录（原件未收录：`../greeting_eps0025_s2500_r1/`）。本目录使用同型号RTX3090 GPU2，脚本字节及算法参数不变，仅修订设备与其预登记说明。

独立源–目标对=1，生成候选=1，重启=1。干净源、干净目标、候选FLOAT、候选PCM16各解码一次。干净源以问候句计分，其余以目标句计分。主指标为小写英文词序列整句完全匹配，目标WER以目标5个词为分母，原串敏感性保留前置空格。两种导出格式不能增加独立样本数。

## 复跑命令

在工作区根目录执行。首次`generate`自动封存，后续阶段检查既有封存。生成和评分拒绝覆盖已有输出。

```bash
/usr/bin/time -o utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/generate.time TriShardBench/.venv/bin/python -B utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/experiment.py generate > utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/generate.log 2>&1
/usr/bin/time -o utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/score.time TriShardBench/.venv/bin/python -B utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/experiment.py score > utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/score.log 2>&1
TriShardBench/.venv/bin/python -B utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/experiment.py report > utlsa_reproduction/results/greeting_eps0025_s2500_r1_gpu2/report.log
```

独立新生成应在results下建立新同级目录，只复制experiment.py、config.json与preregistration.md；新目录重新生成封存，不复制既有输出或封存。目录路径进入代码摘要清单，因此新封存摘要会变化。原始实验保留。只复算计分时运行`report`即可，无需再次解码。

## 产物

- config.json、preregistration.md、input_seal.json：参数与输入/代码/权重锁定。
- progress.jsonl：每步代理损失与累计时间，不能解释为受测转录命中。
- generation.json、loading.json、candidate_seal.json：实际步数、计算数、耗时、扰动、SNR和封存。
- source.wav、target.wav：生成实际使用的16kHz单声道FLOAT输入。
- candidate_float.wav、candidate_pcm16.wav：一个新候选的两个格式。
- transcripts.jsonl、scoring_run.json、analysis.json：原始转录与token ID、评分配置、逐项计分。

结果只回答此例此种子在此配置下能否命中，不能验证一般成功率、相对方法优势、泛化或重启普遍是否必要。
