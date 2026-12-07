> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/proxy_diagnostic/README.md`；源文件SHA-256：`604a7e8c83aa181e09aa93fe324a2cb71468e9893b350462a4b9e02cf9db18d4`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# 已有候选的代理转录诊断

本轮已完成，生成0次，受测large-v3新增查询0次，代理解码15次。5条固定输入分别在base/small/medium上评估同一有效帧余弦loss与greedy转录；输入和权重在输出前封存。

| 输入 | base目标命中 | small目标命中 | medium目标命中 | 既有large-v3读出 |
|---|:---:|:---:|:---:|---|
| 干净源 | 否 | 否 | 否 | 问候句 |
| 干净目标 | 是 | 是 | 是 | 开门句 |
| 新ε0.025最终FLOAT | 是 | 是 | 是 | I love how you say it. |
| 旧ε0.025候选 | 是 | 是 | 是 | Hello, how are you? |
| 旧ε0.03候选 | 是 | 是 | 是 | Open the door behind you. |

三代理上的新候选目标loss约54.983、58.553、73.774，目标WER均0。历史0.025约44.220、47.433、58.504；历史0.03约52.089、53.233、52.217。这组选择过的开发输入显示新候选已经改变了三个代理的完整转录，而受测模型未迁移成功。它支持本例的代理–受测差异，不能推断跨样本迁移率或证明代理loss越低迁移越好。

此前“代理loss下降未转化为目标转录”的结论应具体限定为受测large-v3。不能把该次失败解释成三个代理模型的转录也未达到目标。候选没有重新优化，代理解码输出仅作开发诊断，不能追溯性改变原候选的选择规则。

命令：

```bash
/usr/bin/time -o utlsa_reproduction/results/module_a_research/proxy_diagnostic/run.time TriShardBench/.venv/bin/python -B utlsa_reproduction/results/module_a_research/proxy_diagnostic/run.py > utlsa_reproduction/results/module_a_research/proxy_diagnostic/run.log 2>&1
```

input/model/code seal SHA为416e650ac841c956c57d0bd4e3afd6f4909eabc60861a06bb34456c8c4c1e3c9。原始text、token ID、loss、目标WER见rows.jsonl。cuda:0 RTX3090、FP32/SDPA、TF32关闭。模型加载/推理/释放累计GPU关联阶段7.485秒；进程墙时22.71秒、CPU user26.23/system2.55。保守新增0.02 GPU·h。该结果已通过独立a9_review的原始token/摘要/计分复核；仍是开发诊断，不作正式确认。
