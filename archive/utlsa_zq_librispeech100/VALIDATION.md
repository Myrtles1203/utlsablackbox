> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_zq_librispeech100/VALIDATION.md`；源文件SHA-256：`9b0614e43b6c1f1569ec2e3ed055ea6f20b441f70bb639a6db16cc039841218b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 本机验证记录 — 2026-12-07

最终源码通过 **67项CPU测试**（算法9、模型14、分析20、运行器24）。
原始输出和耗时见 `validation/cpu_tests.txt` 与 `validation/cpu_tests_receipt.json`。

```bash
CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 python -B -m unittest discover -s tests -v
python -B -m zqbench verify-inputs
python -B -m zqbench plan --devices 0,1,2,3,4,5
bash -n scripts/start_6gpu.sh
```

已验证：

- 100对原输入的字节SHA、34名说话人、10目标及与旧六对的源说话人隔离；
  原manifest SHA保持不变，详见 `validation/inputs.json`。
- 独立样本Adam、投影与零填充；ZQ历史梯度/共享噪声更新和中途恢复；
  输入或目标变化时拒绝沿用检查点。
- 随机小型真实Transformers Whisper的CPU前向和输入梯度、分批与逐条的一致性、
  EOS计分、目标缓存及样本间损失隔离。使用随机权重，不是预训练攻击实验；
  CPU测试中的梅尔变换使用替身，真实torchaudio/CUDA路径仍需目标机验证。
- 全分母、未知输出、四格配对、说话人bootstrap和退化结果处理。
- 至多六张物理卡的全阶段冻结；失败加载、复制与恢复计费；预算耗尽、
  中断故障注入、原子终态，以及正常发布后仍能评分。
- 独立reviewer另用包内四模型分词器核验全部10个目标句的前缀、EOS及往返解码。
  最终独立复核无未解决的实质问题，范围见 `validation/independent_review.json`。

CPU计划显示：正式生成83.33 GPU·h，旧六对校准3 GPU·h，
另计显存探测、加载、评分及失败恢复；六卡正式生成理想下界13.89小时。
该值是计划，不是实际耗费或攻击结果。

**本机没有加载预训练权重、生成候选、运行GPU或测得新成功率。**
新GPU/ASR费用均为0，旧研究账本不变。目标服务器须先完成实际权重SHA核验、
显存探测和旧六对代理校准。校准门槛未通过时停止100例比较并保留诊断。

本包的67项通过仅支持CPU实现与恢复逻辑；不证明真实CUDA轨迹、3090显存容量、
ZQ优化有效性或迁移优势。对应验证由启动脚本的显存探测和校准阶段实际执行。
归档清单 `PACKAGE_SHA256.json` 可用于核对收到的源码、输入和验证记录。
