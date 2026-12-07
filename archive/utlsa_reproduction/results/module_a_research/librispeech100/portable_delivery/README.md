> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/librispeech100/portable_delivery/README.md`；源文件SHA-256：`d3334f597655c180d6b5297fce5bc37b4694f6ee53047c91353bc11ac9b4a1d2`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 八卡可移植工程交付（2026-12-01）

已推送到 https://github.com/Myrtles1203/utlsablackbox.git 的master，提交73319d81a492f52602d9fb77f94784b0d28e0cd3。独立代码包位于utlsablackbox_export；归档utlsablackbox_8gpu_20261201.tar.gz。delivery.json记录摘要、转移检查和推送状态。

包含100对冻结源–目标、旧六对校准、UTLSA/RGE/DGWE/CE/full、外置模型映射/47文件SHA登记、八卡启动器、预算/恢复/评分/统计。RGE/DGWE仍为本研究适配。没有上传模型权重、旧test/确认集或历史攻击检查点。

独立core/engine/launcher/reviewer有界协作完成，全部77个组件测试通过。两个material问题修复：正式未知/截断额度耗尽后的全分母分析；after-work硬件异常不被提升为成功。所有原始凭据、费用、unknown保留，校准未知继续阻断选优。raw log见本目录。

用真实100对重新执行独立工程的CPU prepare/verify，500初态/分支、100rawdraw、10目标，四模型47文件完整SHA重新计算通过。80.50wall/38.49user/6.86system秒；从archive新解压目录复核225个文件SHA、输入和11stage dry-run通过，不依赖旧工程或模型配置。未验证真实GPU/ASR或8卡性能；本机nvidia-smi四卡探测与逻辑4..7不可用均保留。

复跑命令详见仓库README。运行入口为 bash scripts/start_8gpu.sh /data/utlsa-run 230 configs/models.json；该命令在新服务器显式启动并设置本轮额度，上传本身没有增加旧预算或启动实验。旧账仍28.51/30GPUh，剩1.49；本轮GPU新增0、ASR新增0。模型与文件地址须在新服务器重新登记，不复用本机封存。

## ModelScope 镜像（2026-12-01）

用户指定私有数据集仓库 https://modelscope.cn/datasets/myrtles/utlsablackbox 已同步，master提交 `1cfeeb0dc3dc0b91f2e14dc68873f5b27cdafe4c`。保留其初始化提交为merge parent，完整Git树与GitHub `73319d8` 相同。远端重新克隆后225项包摘要全部匹配，226个受控文件齐备，11-stage CPU dry-run通过。写权限凭据未写入仓库或Git远端URL。详细证据见modelscope_sync.json；没有运行GPU或ASR。
