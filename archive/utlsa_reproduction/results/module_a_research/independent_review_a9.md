> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/independent_review_a9.md`；源文件SHA-256：`5948b27f1c3ff735283c6f1b9ba40f09a500fa998c8b11654dff33dd8079952f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A9独立复核记录

复核者：独立只读子代理`/root/a9_review`，由根代理记录其最终报告。GPU调用0，无产物写入；根代理没有把实验执行者自检当独立复核。

50项轨迹封存文件、44项代理诊断封存文件、113项轨迹产物摘要一致。651个encoder张量摘要直接与原safetensors核对一致（base97、small187、medium367）。确认实际调用现存旧类及新函数，各64步、同保存初始delta；模型实例独立存储、同权重FP32/SDPA/eval。

28个记录梯度均逐位对应已标明的累加方向，旧medium→small→base，新base→small→medium，反向的28个均不逐位相同。CPU独立Adam回放与CUDA记录差最大1.86e-9；投影、最终波形、步数及正常/异常/后置检查失败时的hook恢复通过。7个检查点的波形和固定输入梯度差异独立复算一致。

代理原始token IDs独立解码后共15唯一记录，12个目标命中包含3个干净目标；3个候选×3个代理共9/9目标命中，干净源0/3。WER、原串、loss及主汇总一致。轨迹GPU关联127.047709秒/进程142.08秒，代理GPU关联7.484782秒/进程22.71秒；账本0.05+0.02覆盖相应进程。CPU user/system分别145.29/4.11、26.23/2.55秒。

唯一P2复跑文档问题已解决：冻结run.sh只到analyze.py，原README未清楚说明需要事后review_analysis.py纠正求和方向标签。README现明确完整步骤及新目录复制注意项；冻结run.sh和input seal未改，manifest已刷新并再次核对。纠正不改变主统计。当前无未解决的实质发现。

独立复算方式：`CUDA_VISIBLE_DEVICES=''`、冻结venv `python -B`、`torch.load(...,map_location='cpu',weights_only=True)`、流式SHA、CPU safetensors、Tokenizer.decode。可重复的封存校验命令见trajectory_check/README.md。

结论边界：支持本轮状态/前端/目标一致，固定输入新旧梯度差异与观察到的重复波动同量级；两次重复并不建立波动分布或2500步等价。严格确定性诊断在反射填充反向失败。代理命中为已选择开发输入上的描述性结果，未证明总体迁移率；large-v3现有新epsilon0.025评分仍失败。
