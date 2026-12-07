> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_zq_librispeech100/README.md`；源文件SHA-256：`5d1a4a1542365ec71d638de34220b8e82acaa80fce30e40607320e1ce47d1d28`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# UTLSA / ZQ：LibriSpeech100，共享 Whisper，最多六卡

这是可独立运行的开发比较仓库。复用上一轮**完全相同的100个源–目标对**，
在相同 Whisper base/small/medium 代理上比较 UTLSA 与
**ZQ-sharedWhisper-Linf-v1**，最终由未参与优化的 large-v3 离线评分。
无需原研究工程，不连接真实执行设备，不调用商业API。

ZQ是依据论文重新实现、按用户要求迁移到共享Whisper的版本，**不是作者代码或原论文结果复现**。
原论文四种NeMo代理、相对幅度约束与我们不同。详细保留项和适配项见
[docs/PROTOCOL.md](docs/PROTOCOL.md)。旧63/100保存在 `reference_results/`，
只供历史参照；正式配对比较会在同一新运行中重跑UTLSA。

| 项目 | 本次设置 |
|---|---|
| 输入 | 已有 LibriSpeech dev-clean 100对；34名说话人、10个固定目标 |
| 开发校准 | 原有六对；与100例源说话人隔离 |
| 方法 | UTLSA 与 ZQ-sharedWhisper-Linf-v1 |
| 共同代理 | 冻结 base / small / medium；FP32、SDPA、TF32关闭 |
| 受测 | 同一冻结 Whisper-large-v3；全部候选封存后评分 |
| 约束 | 保留原波形，绝对L∞ ε=0.05，单候选/请求 |
| 预算 | 每对每方法1500 GPU秒，批量B的额度为B×1500秒 |
| 主指标 | 小写英文词元序列整句完全匹配；全100分母 |
| 辅助 | 原串匹配、目标WER、SNR、L∞、完整费用与失败 |
| 主比较 | UTLSA−ZQ；按说话人整簇配对bootstrap 95%区间，+10pp门槛 |
| 研究身份 | 已见面板上的新增开发比较，不是独立确认 |

## 安装与下载

从 ModelScope 仓库下载 `zq_attack_librispeech100` 文件夹，或解压相应独立压缩包后进入目录。
需要 Linux、Python3.12、支持CUDA12.4的驱动，建议预留100GB磁盘。

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cu124
python -m pip install -r requirements.txt

python scripts/download_models.py \
  --model-root /data/utlsa-models --output-config configs/models.json
```

已有上一轮模型时，可以沿用原 `models.json` 的四模型目录；下载脚本支持
`--endpoint https://YOUR_HF_MIRROR` 和 `--offline`。不自动替换模型版本。
首次核验全部权重真实SHA；之后按记录的文件大小/修改时间检查缓存，二者不会混称：

```bash
python scripts/verify_models.py --models-config configs/models.json
python -B -m zqbench verify-inputs
python -B -m unittest discover -s tests -v
python -B -m zqbench plan --devices 0,1,2,3,4,5
```

`plan`、输入检查和CPU tests不运行GPU。没有下载模型也可以执行 `plan` 和输入核验。

## 一条命令运行

以下命令会在目标服务器实际使用GPU。第二个参数是**本次新工作目录的累计总预算**，
不是每个阶段各自的额度；示例100 GPU·h包含校准、生成、评分、失败和恢复余量。
它不修改旧服务器或旧实验账本。

```bash
# 建议放在 tmux/screen 会话内执行。默认只用物理GPU 0..5。
bash scripts/start_6gpu.sh /data/zq-ls100-run 100 configs/models.json
```

如需使用另一组六张或更少GPU：

```bash
DEVICES=0,1,3,4,6,7 bash scripts/start_6gpu.sh /data/zq-ls100-run 100 configs/models.json
```

同一工作目录的物理UUID白名单从首轮固定，**全部阶段合计最多六张不同物理GPU**。
不会自动借用未指定的第7/8张卡，不改功率、不停止其他用户进程。每卡一个常驻进程，
子进程只看见自己的一张卡。

启动流程：旧六对显存探测 → ZQ有限学习率校准 → 100例两方法生成 →
完整候选封存 → 四模型统一评分 → 独立文本统计。
ZQ须在旧六对中至少两对实现全部三代理整句命中，才进入100例比较；
未通过时保留全部诊断并停止正式比较，不能把未优化成功的实现当弱基线制造优势。

正式生成计划为 `100×2×1500/3600 = 83.33 GPU·h`；校准计划3 GPU·h，
另含显存探测、模型加载、评分和恢复。六卡生成墙时理论下限13.9小时，
固定批分配及收尾会增加时间；最终看实际账本。

## 显存利用与公平计费

运行器保持三个代理常驻显存，缓存目标特征，并使用独立样本批处理。
仅在旧六对上探测批量1/2/3/4/6/8，默认保留约15%显存余量；
选所有指定设备、两种方法都能承受的共同批量，再冻结到正式运行。
不会用无效张量占满显存；显存占用率本身不是性能指标。

每条语音有独立扰动及Adam状态，前端最大值、有效帧及损失都按样本归约。
同批两法在同卡执行、顺序轮换。**例如B=4时每方法有6000秒批卡时，均分到每例1500秒**；
不能把整个批量只计1500秒后声称仍与单例同成本。
批处理可能改变GPU数值轨迹，旧单例63%不会冒充新执行结果。

## 分阶段、恢复与导出

也可逐条执行（所有GPU命令使用同一个累计预算值）：

```bash
python -B -m zqbench profile --work-dir /data/zq-ls100-run --devices 0,1,2,3,4,5 --budget-gpu-hours 100
python -B -m zqbench calibrate --work-dir /data/zq-ls100-run --devices 0,1,2,3,4,5 --budget-gpu-hours 100
python -B -m zqbench run --work-dir /data/zq-ls100-run --devices 0,1,2,3,4,5 --budget-gpu-hours 100
python -B -m zqbench score --work-dir /data/zq-ls100-run --devices 0,1,2,3,4,5 --budget-gpu-hours 100
python -B -m zqbench analyse --work-dir /data/zq-ls100-run
python -B -m zqbench status --work-dir /data/zq-ls100-run
```

中断后执行同一启动命令即可续跑；不重抽初始扰动、不清零已耗时间。
完整检查点包含Adam或ZQ尚未结束的内循环、历史梯度、噪声与RNG。
改变算法参数、代码、模型或设备白名单时应另建工作目录，保留旧账本。

主要产物：

- `memory_profile.json`、`calibration.json`：显存批量、学习率选择与代理门槛。
- `checkpoints/`、`jobs/`：完整状态、逐轮事件、原始stdout/stderr与资源凭据。
- `candidates/{method}/{pair_id}/`：真实FLOAT WAV、SHA、扰动指标及失败状态。
- `candidate_seal.json`：全200个请求的统一封存清单。
- `scoring/rows.jsonl`：原始转录、token IDs、截断/缺失与候选SHA。
- `budget_ledger.json`：并行物理卡时相加；CPU user/system单列。
- `analysis/`：逐条结果、配对四格、按目标/时长分组、SNR/成本及结论。

请至少回传 `candidate_seal.json`、`run_plan.json`、显存/校准记录、`candidates/`、
`scoring/`、`analysis/`、`jobs/` 和 `budget_ledger.json`。
仅上传统计CSV将无法独立核对真实波形约束与完整执行链。

本机完成的测试及未完成的GPU验证见 [VALIDATION.md](VALIDATION.md)。
来源、许可和与原论文的差异见 [NOTICE.md](NOTICE.md) 与 [docs/PROTOCOL.md](docs/PROTOCOL.md)。
