> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_acl2027/results/module_a/followup/backup_notes.md`；源文件SHA-256：`5e21bb3fe14deece544372b19d926d127b94a9dfc7a165a0ba15c5af10bebeaf`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 压缩备份复查

清查范围为本科项目、VoiceAssistantSecurity 和 TriShardBench 下的研究压缩包，以及工作区顶层名称可识别的同项目备份。所查范围内的压缩包均在 TriShardBench。检索了 43 份档案及其一个内嵌包，共 73,880 个普通文件成员出现。按包的 SHA-256 去重后有 42 份不同字节的档案。逐成员查看路径，为其中 21,336 个常见文本格式成员检查本科路径、表号、方法名、large-v3 标签及历史文件名。另核对维护目录的 25,246 行文件索引。环境依赖、模型目录、版本库对象、链接指向与工作区外备份不属于压缩档清查。嵌入图片、二进制和源文件正文只允许按文件名查找和摘要核对。没有因大小上限或压缩格式跳过的嵌套成员，也没有大于文本筛查上限的目标文本成员。[包和成员摘要](backup_scan.json)

按文件名、所属后期实验目录或相关标识筛到 1,282 次候选成员出现。按 SHA-256 合并为 114 个不同文件，其中 35 个与 A1 已封存输入字节相同。其余多为后期数据清单和说明中保留的旧源路径。表 5-9 标记、UTLSA 标签与本科结果目录均未检出可归属的原件。筛查覆盖已知名称、标识及文本格式，缺少这些线索的重命名记录和未列格式不能靠这次检索识别。

| 优先线索 | 打包记录和运行级关联 | 影响及仍缺原件 |
|---|---|---|
| 10 月单代理和集合备份 | 10 月单代理的生成档和 10 月集合最早、完成两档的生成凭据均为 A1 已封存成员的字节副本。后续若干备份携带同一集合档。 | 这批开发资料对应后期模型读出。仍缺表 5-9 的 base 和 tiny/base/small 集合两行原始运行编号及完整尝试记录。 |
| 后期清单唯一出现 large-v3 的一条线索 | `attack-development-20261009.tar.gz` 中 `data/dev/safety-dev-v2/manifest.json` 的 `/assets/7`。封存成员 SHA-256 为 `631ec47eb9ba955a50e26004f8a9a869afc585fe26c0c5edc279e8b40efb8716`。内嵌生成记录声明的原件 SHA-256 对上 A1 中一份三月逐次结果。备份音频、清单声明及原归档候选的 SHA-256 三方一致。内嵌记录与三月原件的六处差异均在路径字段，运行编号、时间和转录相同。 | 可将后期打包中的候选身份明确关联到同一个三月开发尝试。三月代理为 base/small/medium。缺同时绑定该次执行的代码、模型修订、尝试顺序及预算账。分母不增加。 |
| 10 月 16 日 ASR 日志 | `semantic-linkage-development-20261016.tar.gz` 的单条 `asr-attempts.jsonl` 按登记 SHA 和输入音频 SHA 绑定 `audio-registration.json` 与 `audio-result.json`。输入和源文件的摘要均从同包原件核对。登记使用 eSpeak、CPU 及 faster-whisper-small，结果存有实际转录。 | 支持后期开发中这份语音对照记录了一次 ASR 调用。缺表中生成候选、large-v3 原始读出、两侧同预算数据与分阶段资源账。主比较和成本的配对分母不增加。 |

逐项定位、摘要和差异指针见[两条候选关联复核](backup_witnesses.json)。这两条关联均通过单独的备份索引摘要校验后核对。音频只用于身份核验。

## 复算

在工作区根目录用 Python 3.12 标准库运行。全量清查支持重建归档索引。第二个命令在已封存索引上复核两条关联。

```bash
set -o pipefail
study=utlsa_acl2027/results/module_a/followup
python3 -B "$study/backup_scan.py" scan | cmp - "$study/backup_scan.json"
python3 -B "$study/backup_scan.py" witnesses \
  --index-sha256 c6316ec795ecde412e778c98c345d54010837b34a002c156fc6569045330aab3 \
  | cmp - "$study/backup_witnesses.json"
```
