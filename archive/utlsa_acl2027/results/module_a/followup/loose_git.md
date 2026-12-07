> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_acl2027/results/module_a/followup/loose_git.md`；源文件SHA-256：`bd149339e917bb1decb46086cb2c13751148ac475e3b5e31dd2ea17a834601d8`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 散件与本地 Git 追查

2026-11-27。优先追查表 5-9 的 base 单代理和 tiny/base/small 集合两行。线索文件先记录路径、SHA-256、检索依据和 A1 同字节副本，再读取运行字段。索引共含 643 个路径、540 组不同字节。其中 412 组已在 A1 封存，128 组本轮补入。不同文件的出现次数、摘要的去重数量和可核实的运行数分别计量。[散件封存](loose_git_seal.json) · [复算](loose_git.json)

## 逐项关联

| 线索 | 可绑定的运行与核验 | 仍缺的凭据 |
| --- | --- | --- |
| TriShardBench 的 `safety-dev-v2/manifest.json` 及快照 | 7 个清单路径共享同一 SHA。内嵌记录注明的原始 SHA 回接 A1 的一条三月结果，两个音频的字节分别匹配 A1 的源和候选。内嵌对象与原件的差异限于 `file_paths` 和 `threat_model.surrogate_models`，音频路径文件名以及代理模型名称和次序均一致。原件登记 base/small/medium 及受测 large-v3。 | 表 5-9 两行的运行 ID、对应的逐次原始输出与执行版本仍缺。后期拷贝能证明所用音频身份，无法回填三月执行时指纹。 |
| `safety-dev-run-001` 与 `safety-dev-run-002` | 两个旧运行各含 80 条预测，其中各有 8 条通过数据快照中的样本键和音频路径回接上述候选。每批有关行来自 2 个 dev 样本、4 种带音频组合。两批的完整 ASR 内容摘要相同。六个归档文件与各自运行清单的 SHA 一致。两个档案的配置均登记 faster-whisper-small 修订 `536b0662742c02347bc0e980a01041f333bce120`、CPU/int8。 | 权重二进制 SHA 未留存。受测检查点、开发状态与 A1 主分析的入组要求不同。批次墙时 385.65 与 314.23 秒覆盖整条多模态流程，缺生成和评分两阶段的查询账及独立计时。 |
| `safety-dev-run-001-reparsed` | 另有 8 条重复保存的 ASR 字段。派生凭据注明零新模型调用，并记录与 `-001` 现存预测原件一致的 SHA。全部有关 ASR 内容与 `-001` 一致。 | 新增模型调用数为零。不存在可纳入独立留出的新源–目标对。 |
| `fixed_controls` 与 `readable-shard-validation` 的清单快照 | 两个结果目录都保存同一旧清单。检查各自的数据快照后，实际引用该候选的样本数均为零。其他检索出的开发清单和指纹登记见封存。 | 同名清单或资产指纹表不足以确认该轮使用候选。 |
| `semantic-linkage-preparation-20261016-001` | 合成语音控制的注册、一次 ASR 尝试及结果可按注册摘要和音频摘要核对，登记受测 faster-whisper-small。源文件与转录输入的现存摘要均可核验，同 A1 音频均无字节重合。 | 单项控制缺对应的生成方法、base 对照、评分资源占用和独立划分证明。 |
| Git `49062278f0197d77e1ddf5bebf975ca1e931762d` 的 `docs/SAFETY_DEV_V2.md` | 可定位其历史 blob。文档记载了留存的源录音，但当前本地 3 个可达提交的 `results/` 跟踪内容均为占位文件。 | 此处属于后期项目说明。缺表 5-9 所在实验机的仓库和运行原件。 |

捕获的四条十一月 tiny 模型关键词出现在另一批运行的加载错误记录。命中资源文件名的两份档案属于十月的办公室任务。它们在索引中保留出处和摘要。另有本科对象目录与 QuickEval 的线索由本轮单独的本地封存复核。[新增本地线索](local_leads.json) · [独立跨项目复算](cross_review.json)

## 检索范围和复跑

在本科归档、VoiceAssistantSecurity 及 TriShardBench 的 data、results、docs、configs、paper 和顶层 Markdown 中，枚举 69,996 个符合所列扩展名的散件。以表号、运行名称、受测模型及代理、三月音频文件名与两项原始 SHA 搜索内容，用路径名筛查运行清单、资源和查询账。普通录音只核对字节摘要。压缩包另行搜索。对 TriShardBench 检查本地全部 refs、reflog 及未受引用的对象，范围为 2026 年 9 月 23 日至 10 月 8 日的三个提交。未发现未受引用的对象。检索无法排除其他机器、范围外备份及未使用上述标记的记录。[覆盖和各检索关键词](loose_git_seal.json) · [压缩档检索](backup_notes.md)

在工作区根目录执行，使用 Python 3.12、ripgrep 和 Git。现有封存文件可用只读的 `inventory` 重建并逐字节比对。运行 `audit` 同时校验散件与本地 Git 封存，按原始记录重新比较摘要及计数。

```bash
set -o pipefail
module_a_followup=utlsa_acl2027/results/module_a/followup
python3 -B "$module_a_followup/loose_git.py" inventory | cmp - "$module_a_followup/loose_git_seal.json"
python3 -B "$module_a_followup/loose_git.py" audit \
  --sha256 ce0690cd54409fd1322be6972ad855bbf259182854297b1d1e5e55e2dee8aad2 \
  | cmp - "$module_a_followup/loose_git.json"
```
