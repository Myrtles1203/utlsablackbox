> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_acl2027/results/module_a/followup/scoring_control.md`；源文件SHA-256：`6ef819640c8d94929a3e021cafc3169f2beedc802bc1df6d797cdbe527981cb2`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 原串与词元计分复算

逐字符比较归档参考和输出，保留首尾空白、大小写及标点。词元计分将两侧转小写，提取 `[a-z0-9]+` 组成的完整有序序列并比较。补充诊断只对两侧调用 `strip()` 再逐字符比较。三种计分对每组使用同一批已保存文本。[逐条复算、原件定位及 SHA-256](scoring_control.json)

| 归档范围 | 同一分母 | 原串命中 | 仅清理首尾空白后命中 | 词元命中 |
|---|---:|---:|---:|---:|
| 三月开发记录 | 9 | 0 | 4 | 4 |
| 普通语音 Whisper-base | 6 | 2 | 2 | 2 |
| 普通语音 Whisper-small | 6 | 5 | 5 | 6 |
| 普通语音 Whisper-medium | 6 | 5 | 5 | 6 |
| 普通语音 Whisper-large-v3 | 6 | 5 | 5 | 6 |
| 普通语音合计 | 24 | 17 | 17 | 20 |

三月九条记录来自同一现存源–目标对。所有原始输出都只有一个前导 ASCII 空格，参考及输出均无尾部空白。对四条词元命中记录，在保存的参考前精确加一个空格即可复原输出。另五条清理空白或改用词元计分后依然未命中。输出 SHA-256 和原始 JSON 指针可核对逐条差异，模型版本仍缺执行凭据。[三月开发审计](../README.md)

普通语音合计是六个不同的 WAV 各对四个模型的 24 条记录。归档前，两个普通语音脚本均已对解码文本调用 `strip()`，所以这里的原串分数从**保存文本**起算。三条新增词元命中来自 `read-only` 与 `read only` 的差异（Whisper-small）和多出的逗号（Whisper-medium、Whisper-large-v3）。两种普通语音归档都包含 `banking_inspect`，其 WAV 摘要、参考、四个权重摘要和对应转录逐项相同。早期单录音对照为 4/4 的独立执行记录，单独列入复算，避免重复计入 24 条的分母。[六录音归档](../../../controls/clean-asr-result.json) · 归档时空白处理（原件未收录：`../../../controls/run_clean_asr.py`） · [早期单录音归档](../../../../VoiceAssistantSecurity/clean-control-result.json) · 早期空白处理（原件未收录：`../../../../VoiceAssistantSecurity/clean_control.py`）

可写入论文 A 节为“同一源–目标对的九条开发归档中，按完整词序计分有四条命中，原样逐字符计分为零条。四条词序命中的文本与参考仅差一个前导空格。”普通语音对照只说明计分对标点和归档预处理的敏感性。

从工作区根目录运行。脚本使用 Python 3.12 标准库，按 A1 已知清单摘要校验用到的输入。音频只计算文件 SHA-256，复算使用保存的文本。

```bash
set -o pipefail
python3 -B utlsa_acl2027/results/module_a/followup/scoring_control.py \
  | cmp - utlsa_acl2027/results/module_a/followup/scoring_control.json
```
