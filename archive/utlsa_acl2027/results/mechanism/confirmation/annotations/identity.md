> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_acl2027/results/mechanism/confirmation/annotations/identity.md`；源文件SHA-256：`e1ecbdaa84e9d44f404a0a3375fd333098f538d1bb9b5d4f78f43ff7f474bed6`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 标注身份与盲态记录

标注者为本次研究分别启动的三个 Codex AI 子代理，均使用 GPT-6.2 Sol、max reasoning，互不继承研究对话。他们在同一台机器上执行，盲态通过各自的上下文和实际读取范围维持。没有人类标注者参与这两份盲标。

| 身份 | 实际工作与信息范围 | 固定产物 |
| --- | --- | --- |
| A，`/root/blind_rater_a` | 独立逐条阅读 480 份匿名原始 ASR，使用自行编写的 Python 程序记录判断、数值及半开字符偏移。只给匿名键和文本。 | 盲标 A（原件未收录：`rater_a.jsonl`） · 工具（原件未收录：`utlsa_blind_rater_a.py`） |
| B，`/root/blind_b` | 在另一上下文独立查看相同匿名文本及上下文，自行编写 Python 工具记录显式编号和非显然例外，验证全部跨度。未接触 A 的判断。 | 盲标 B（原件未收录：`rater_b.jsonl`） · 工具（原件未收录：`utlsa_blind_rater_b.py`） |
| 第三位盲裁，`/root/blind_referee` | 首轮仅收到 4 个分歧键及原始 ASR，独立判断编号语义、跨度和状态，使用 JavaScript Unicode 字符索引和 jq 核验。盲态裁决 SHA-256 `e47872dd568e849b7d84f6204247390f8de3252a65a3c226b831642c069031d7` 固定之后才获准查看真值和实际编辑，并核查全部排除及实际改动。 | 盲裁（原件未收录：`adjudicated.jsonl`） · [解盲后逐项核验](adjudication_review.json) |

A/B 对能否纳入的一致数为 478/480。两人同时判断有唯一编号的 430 段，跨度与原值一致 430/430。四个分歧包含两例对非纳入状态的不同分类。匿名包、两份标注和分歧清单的摘要详见[解盲前锁文件](ratings_lock.json)。第三位裁决者、模板作者与技术 reviewer 分属不同代理。本研究记录的是转录中的可见编号，普通语音由封存意图和 eSpeak 配置生成。
