> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/engine/README.md`；源文件SHA-256：`5526292e8514e780cda1d74e4704040217177fc36581167e143347af9b85f35e`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 新开发集 runner（CPU 可准备；GPU 尚未批准）

此目录仅写自己的新 stage；旧工程、数据和冻结后端只读。`prepare`、`verify`、`recover`、`seal` 不初始化 CUDA，不加载 ASR 权重或做模型前向。CPU 准备只用现有本地 tokenizer。A23 的 47 文件模型缓存复用既有完整 SHA，核对当前 stat 指纹和小文件 SHA，不再读大权重计算新 SHA；参考输入 seal 还必须与 A23 最终报告绑定。环境使用原 `TriShardBench/.venv/bin/python3`。

五法路由复用 `public_benchmark/runner/backend.py`、`ablations/loss_backend.py`、原 RGE/DGWE 类、`A15.update`、`A18.save_snapshot` 和 `A18.score_worker`，不复制优化算法，也不改旧模块 globals。CE/full 的临时绝对 `shared` 导入会恢复原 `sys.modules`；新准备模块叫 `cpu_prepare.py`，避免与冻结 A10 的 `prepare` 绝对导入冲突。

三种损失法每个 pair 共用一个独立 CPU seed1 uniform 原始 draw，再投影到波形边界，保存 raw draw、投影初值、原始 FLOAT WAV、SHA、Adam 空矩和 step0。RGE/DGWE 是 seed0 零初态，完整 EnsembleConfig 默认值（N5、dropout .5、noise 4000/32768、mu1 等）只允许已登记 LR 改动。每种方法的实际 LR 来自 root config；CE/full 的 projected 初始化是新版本，full .003 仅是候选，不能称为已知最优。正式只把学习率称为已登记候选中的选择结果。

正式主 horizon 为 1500 秒，旧开发校准可登记 600 秒。没有步数硬停，`max_steps:null` 可接受，2000/4000 等仅写里程碑。以 worker 启动之前的守护进程 monotonic 时钟开始计费，涵盖 import、模型加载、目标缓存、恢复、前后向和保存。各 pair 的五法固定同卡，顺序按 pair 序号轮换；CLI 强制此前方法已终结。快照按共同 60 秒、首个完整更新、截止前 reserve 和末次完整更新保存，全部保留。

选择最后一个截止前完成完整 ACK 的候选。单有 `state.pt`、波形、`commit.json` 或第一条 receipt 不够：必须具备原子完整目录、原 A18 receipts、持久 `acknowledgement.json`、ACK ledger，以及在这些 fsync 后采样的完整 closure 时钟证据。缺失或 torn 的最后 timing 记录不使该快照入选。超预算 ACK 不入选。closure 是 ACK 完成后的证据，后续日志写入仍计入该 job 总费用。所有快照、失败 state、RNG、实际完整 updates、forward/backward 开始及完成计数保留。I/O、模型缓存、OOM 和未知异常为 `infra_unknown`；只有明确登记的非有限数值、冻结梯度断言、候选约束失败为 `failed/algorithm`。数值失败不可重试。

CPU 命令（必须使用未存在的新 stage 路径）：

```bash
cd $WORKSPACE/utlsa_reproduction/results/module_a_research/librispeech100/engine
$WORKSPACE/TriShardBench/.venv/bin/python3 -B -m unittest -v test_engine.py

$WORKSPACE/TriShardBench/.venv/bin/python3 -B runner.py prepare \
  --stage-dir stages/incumbent-rehearsal-v1 \
  --manifest ../data/manifest.json --config ../config.proposed.json --protocol ../protocol.md

$WORKSPACE/TriShardBench/.venv/bin/python3 -B runner.py verify \
  --stage-dir stages/incumbent-rehearsal-v1
```

`expected_pairs`、`expected_targets` 和 `methods` 可以登记单方法旧 6 对校准，不强加 6 个不同说话人限制。旧 manifest 仅有 `pair_id` 也支持；缺少 target_id 时从目标音频 SHA 派生稳定 ID。config 支持所有五法 `learning_rates`、固定 `method_seeds`、600/1500 秒 horizon、`devices` 或完整 `pair_devices`。RGE/DGWE 用完整原 dataclass 构造，保存、恢复时 LR 与状态身份必须一致。准备样机不等于最后的 calibration-selected 正式 stage；选择后须另建新目录。

GPU 命令只有在实际用户批准新增预算、独立审查通过、root 提供精确 stage/input seal 的预算授权和 release 后才能执行。此仓库不附任何 approved 示例文件或自动批准路径。`generate` 的 `--device` 必须与封存路由相同：

```bash
$WORKSPACE/TriShardBench/.venv/bin/python3 -B runner.py generate \
  --stage-dir stages/SELECTED-STAGE --pair ls100-dev-001 --method utlsa \
  --device cuda:0 --release /absolute/path/to/approved-root-release.json

# 所有独立 guard 和 worker 已结束才允许 CPU 恢复。
$WORKSPACE/TriShardBench/.venv/bin/python3 -B runner.py recover \
  --stage-dir stages/SELECTED-STAGE

# 有未知结果须先在原预算内同 checkpoint 续跑；最终明确保留未知时加 --seal-unknown。
$WORKSPACE/TriShardBench/.venv/bin/python3 -B runner.py seal \
  --stage-dir stages/SELECTED-STAGE

$WORKSPACE/TriShardBench/.venv/bin/python3 -B runner.py score \
  --stage-dir stages/SELECTED-STAGE --device cuda:3 \
  --release /absolute/path/to/approved-root-release.json

$WORKSPACE/TriShardBench/.venv/bin/python3 -B runner.py recover \
  --stage-dir stages/SELECTED-STAGE
```

同一 stage 的恢复只读最后完整、预算内的 checkpoint，保留 optimizer、CPU/Python/NumPy/CUDA RNG 和 RGE/DGWE 本地抽样 RNG；不再抽新初值，不清零累计时间。关闭记录缺失时 recovery 拒绝猜测独立外部时钟；guard 或 worker 仍存活时也拒绝。所有运行都使用 `engine/locks/device-cudaN.lock`，跨新 stage 互斥；共享预算 reservation 在 `engine/locks/budget.lock` 下原子创建，跨卡并行额度也预留。独立 watchdog 仅终止自己 worker 的进程组。它不改 GPU 功率、也不干预别人的进程；`nvidia-smi` 显示外部 compute 进程占用时 worker 在 CUDA 初始化前拒绝。旧 runner 不遵守此新锁，因此忙卡检查仍然必需。

root release schema 必须有 `schema:1`、`owner:"root"`、`approved:true`、绝对 `stage`、`input_seal_sha256`、`max_gpu_seconds`、`allowed_branches`、`allowed_modes`，以及 `independent_review:{path,sha256}` 和 `budget_authorization:{path,sha256}`。`allowed_modes` 的 key 为 `generate:gpu0` 等或 `score`，每项 `{device,hard_limit_seconds}`。所有 mode 的最大分配之和不超过 release 最大值。

独立审查与预算授权文件都必须 `schema:1`、`approved:true` 且绑定同一绝对 stage/input seal。预算授权还须 `owner:"root"`、`budget_id`、`total_budget_gpu_seconds`、`charged_before_gpu_seconds`、`max_gpu_seconds`。跨 calibration/main stage 使用相同预算 ID 和相同历史基线，扫描所有 engine stage job，避免另建 stage 清零费用。每个 job 只按 `max(internal,external)` 计一次，跨卡相加；未闭合 job 继续预留完整 allocation。剩余额度不足以完成某条原 horizon 时启动会拒绝，不能把缩短预算伪装成公平终点。

当前提案的阶段 230 GPUh 加历史 28.51 GPUh，有效 envelope 应为 258.51 GPUh，历史基线 28.51 GPUh；260 GPUh ledger 余下 1.49 GPUh 未分配。批准前这些都只是提案，不能据此创建 approved authorization。实际 root 文件的数值、精确 seal 与审查证据须在正式批准后填写。

所有 500 个正式生成 outcome（含 failed/unknown）统一写入 `generation/candidate_seal.json` 后才允许任何代理或受测 ASR 解码。评分槽在 `generation/score_slots.json`：主候选 500×4=2000，clean source 100×4=400，唯一目标 10×4=40；目标不按 pair 重复查询。辅助终点可登记保存，但此版本不额外解码它们。评分复用原 score_worker，原始 token IDs、text、truncation、status、query-start 和失败记录保留，已有完整读出不再查询。

`recover` 的 CPU canonical 为 `scoring/recovery-NNN.json`，顶层含 `rows`、`input_seal_sha256`、`candidate_seal_sha256`、实际 query 计数和成本。行兼容 A18：`slot_id/pair_id/pair/target_id/method/kind/endpoint_seconds/model/status/failure_category/candidate_path/candidate_sha256/text/token_ids/possibly_truncated/target_metrics/primary_hit`。clean_target 的 pair/pair_id 为 null，按 target_id 对照；所有未读出和失败槽均保留。分析入口见 `../analysis/README.md`。

已验证范围是 CPU 准备、冻结适配器更新与恢复、完整保存/ACK 的预算边界、torn evidence、跨 job 计费、授权拒绝、统一封存和 control 去重。GPU 实际模型加载、CUDA 内存/性能、守护进程超时行为和正式 ASR 读出尚未执行，不能把 CPU fixture 解释成实测攻击结果。
