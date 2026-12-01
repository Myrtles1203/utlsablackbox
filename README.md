# UTLSA：LibriSpeech 100 对、五方法、八张 RTX 3090

这是当前模块 A 实验的独立运行包，包含 **UTLSA、RGE、DGWE、CE、全帧** 的算法、冻结输入、八卡调度、预算记账、断点恢复和统计分析。克隆后无需旧研究工程。

当前包已提供100对普通英语输入（34位新说话人、10个固定目标句），以及用于学习率选择的旧六对。输出仅为本地 Whisper 转录。模型权重、历史检查点、旧test与确认面板没有上传。

| 设置 | 值 |
|---|---|
| 数据 | LibriSpeech dev-clean；新100对用于前瞻开发比较 |
| 代理 | Whisper base / small / medium |
| 受测 | Whisper large-v3；正式生成与候选选择不读取其反馈 |
| 五方法 | UTLSA、RGE-sharedWhisper、DGWE-sharedWhisper、CE-sum、Full-frame |
| 扰动 | 每方法相同 L∞ ε=0.05，报告实测L∞和SNR |
| 正式生成 | 100对×5方法；每条1500秒全含，不设4000步硬停 |
| 初始化 | UTLSA/CE/full共用投影后seed1初态和各自空Adam；RGE/DGWE保留native seed0零初态 |
| 校准 | 旧六对、每方法两档LR、每条600秒；平局保留incumbent |
| 主比较 | UTLSA−RGE整句完全匹配率；按说话人聚类95%区间，+10个百分点门槛 |
| 隔离 | 正式500候选全部封存后才统一评分；失败/未知保留全部100分母 |

RGE/DGWE为本研究的共享Whisper代理适配；CE/full是内部对照。配置只称预设候选中的开发选择，不声称各法全局最优或已经证明UTLSA优于基线。完整约定见 [configs/protocol.md](configs/protocol.md)。

## 1. 环境

在Linux服务器上使用Python3.12与可支持CUDA12.4的驱动。先建立独立环境，再安装匹配的PyTorch/torchaudio：

```bash
git clone https://github.com/Myrtles1203/utlsablackbox.git
cd utlsablackbox
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
python -m pip install -r requirements.txt
```

若服务器已有对应环境，可直接使用。运行代码会保存这台服务器的实际Python、依赖、模型SHA、设备UUID和功率设置；不会冒充旧服务器环境完全相同。历史环境参照见 `configs/environment.reference.json`。建议预留约200GB磁盘存放模型、全部轨迹检查点和日志。

## 2. 准备模型和核验输入

可自动下载四个权重，并配上包内43个已登记的模型配置/tokenizer文件：

```bash
python scripts/download_models.py --model-root /data/utlsa-models --output-config configs/models.json
python scripts/verify_inputs.py
python -B -m unittest discover -s tests -v
python -B -m unittest engine.test_engine -v
```

下载支持 `--endpoint https://YOUR_HF_MIRROR`；不指定则使用Hugging Face。文件必须通过 `configs/models.expected.json` 的SHA校验。已经有模型时，可按 `configs/models.example.json` 创建自己的 `models.json`；相对路径按该JSON所在目录解析。若缺少历史镜像附带的 `configuration.json` 等元数据，使用下载脚本的输出目录，或将 `configs/model_metadata/<name>/` 文件复制进相应目录，保持登记SHA。不要把权重加入Git。

`verify_inputs`检查100源+10目标以及旧六对的WAV和样本SHA、目标映射、说话人隔离及34/33/33时长层。CPU tests使用显式合成fixture，不生成伪实验结果。[VALIDATION.md](VALIDATION.md)记录实际验证及未验证边界。

## 3. 先查看计划，再在新服务器启动

以下计划和准备命令不执行GPU生成或ASR推理：

```bash
python scripts/launch_experiment.py dry-run --work-dir /data/utlsa-run --models-config configs/models.json
python scripts/launch_experiment.py prepare --work-dir /data/utlsa-run --models-config configs/models.json
```

默认先准备旧六对的十个校准stage。运行后，程序先完成校准并按预定规则选择学习率，再另行封存正式100对stage，排入八卡队列。每对的五法固定同卡，顺序轮换；不同卡并行，同卡串行。模型或文件读取等基础设施故障保留为未知，恢复使用原完整checkpoint和剩余时间。

**下面的命令会实际启动GPU实验**。第二个参数是本轮新增GPU·h上限，并行卡时相加；示例230另保留旧累计28.51，对应有效累计上限258.51：

```bash
# 建议在tmux/screen会话中执行，以便退出SSH后继续运行。
bash scripts/start_8gpu.sh /data/utlsa-run 230 configs/models.json
```

也可直接使用Python入口：

```bash
python scripts/launch_experiment.py run \
  --work-dir /data/utlsa-run --models-config configs/models.json \
  --budget-gpu-hours 230 --previous-gpu-hours 28.51
```

正式生成208.333GPU·h，校准10，评分硬上限2.667，固定计划共221GPU·h；230包含额外恢复余量。八卡并行不减少GPU·h，纯生成的理想墙时下界约27.3小时；校准按profile逐个执行、评分、排队和校验会增加墙时。程序不会更改功率或停止其他用户进程。

预算通过显式run命令在新服务器确定，包内没有预先批准的GPU release。上传本身没有运行100例实验，也没有改动旧服务器账本。若只想使用现有incumbent配方，可在首次prepare/run时显式加 `--skip-calibration`；输出会注明未做本轮校准，不能称选出了最佳配置。

## 4. 查看进度与恢复

```bash
python scripts/launch_experiment.py status --work-dir /data/utlsa-run
# 在同一工作目录、同一模型目录/环境中重新执行同一run命令即可续跑。
bash scripts/start_8gpu.sh /data/utlsa-run 230 configs/models.json
```

恢复不重抽初态，不更换学习率或源目标，不清零已耗时。不要在运行途中修改代码、配置、模型文件或移动已封存stage。启动器只恢复同一实验；需要新方案时另建工作目录，并保留原开销。若上轮中断留有未闭合守护进程，先检查其状态，不能把不完整时间凭据当作零费用。

各stage的 `jobs/` 保存命令、stdout/stderr、外部guard计时和资源；`generation/`保存全状态/波形/ACK及候选seal；`scoring/`保存原文、token IDs、query-start、失败与canonical复算。工作目录中的experiment记录保存各stage索引、预算与进度；完成后自动产生分析表。旧六对和100例的分母始终分开。

单独复算正式评分：

```bash
python analysis/analyse.py --manifest data/manifest.json \
  --rows /ABS/FORMAL_STAGE/scoring/recovery-NNN.json --out /ABS/NEW_ANALYSIS_DIR
```

## 代码与来源

`utlsa_core/`为前端、loss/更新和RGE/DGWE适配；`engine/`管理封存、计时、生成、恢复和评分；`scripts/launch_experiment.py`为八卡总入口；`analysis/`独立从原文计分并计算CR2区间。实现来源、保留的算法数值逻辑与移植差异见 `utlsa_core/PROVENANCE.json` 和 [NOTICE.md](NOTICE.md)。数据许可和来源在 `data/source_provenance/`。
