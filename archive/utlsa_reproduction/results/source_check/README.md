> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/source_check/README.md`；源文件SHA-256：`0c9ca5aac7032d1d0d76d3c1e05b559b5d12914f4643bc58c2b527bad12c6a79`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 天气源句案例定位

2026-11-27。用户指出旧案例源句为 the weather today is rainy，目标为 Open the door behind you。使用本地 faster-whisper-small、CPU int8、4线程、固定English、beam_size1，对四条原始素材重新转录以识别文件身份。

| 当前文件 | 本次转录 |
|---|---|
| AudioTransferAttack/source.mp3 | The weather today is very cold and rainy. |
| AudioTransferAttack/source2.mp3 | Hello, how are you today? |
| AudioTransferAttack/target.mp3 | I really enjoy reading books in the library. |
| AudioTransferAttack/target3.mp3 | Open the door behind you. |

天气源与开门目标对应现存source.mp3、target3.mp3。以上是当前原始素材的机器识别，不能据此恢复历史运行当时的音频身份。

在本科AudioTransferAttack的386份result.json中，source字段全部指source2.mp3；本科整个目录也未发现以source.mp3为source字段的result.json。三月output_transfer_local使用问候句到开门句，有4/9词元整句命中、0/9原串命中、去除首尾空白后4/9。output目录另15条有5/15词元命中，但缺受测模型归属。它们均不能作为天气源–目标对的命中率。

2025-12-29配置config_20251229_212355.json确有source.mp3输入，登记目标却是target.mp3，其模型清单为wav2vec2、HuBERT、WavLM、Data2Vec等。次日配置改为source2.mp3/target2.mp3。当前素材与配置能证实天气录音曾被引用，缺天气到target3的逐次输出和总尝试分母，暂不能确认该对历史整句命中率的具体值。没有根据新面板的0命中否定此对可能存在命中。

新检查仅识别四条原始素材并复算已有转录，未新增扰动候选。原始转录、文件SHA、配置字段及386条逐次计分见[result.json](result.json)。复跑从工作区根目录执行：

    HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 TriShardBench/.venv/bin/python -B utlsa_reproduction/results/source_check/inspect_case.py
