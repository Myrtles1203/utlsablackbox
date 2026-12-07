> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/zq_adapter/outer_rms_draft/RESULTS.md`；源文件SHA-256：`42c6c15912cd02f015ac7de5aa737b6cdcf2ab2ef1212127ae1fce1e54f051c6`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A17 outer-RMS optimization result

Neither candidate reached the full target text on any of the four proxies: each proxy scored 0/2, and all-four-proxy attainment was 0/2. Both candidates and all 24 proxy-only scores completed. No large-v3 query occurred.

The common scalar normalization produced the prescribed preprojection RMS .00125. The median realized RMS over the last 50 outer iterations was:

| Pair | Historical sigma0 | Outer-RMS | Ratio | New / old outer iterations |
|---|---:|---:|---:|---:|
| greeting | 2.02984496e-05 | 0.00124618656 | 61.39x | 482 / 423 |
| dev-00 | 2.09997904e-05 | 0.00124614936 | 59.34x | 478 / 431 |

This confirms that the implementation substantially increased realized late steps. It did not produce exact proxy target attainment under this fixed configuration and budget. It does not establish that step size is irrelevant or identify a sole cause of failure.

Dev-00 had partial target-WER improvements on data2vec (.7143→.5714), HuBERT (1.0→.2857), and Whisper-small (.5714→.1429); wav2vec2 stayed .4286. Greeting remained at WER >=1.0 for every proxy, with mixed changes. These observed WER changes do not replace the failed exact-target endpoint. Clean controls and their errors are retained in comparison_table.md and post_run_analysis.json.

Both generation ceilings include initialization, all checkpoints and FLOAT WAV serialization: greeting294.960881734s and dev-00294.930758848s. The final tensors obey the .025 bound with the declared one-float32-ulp WAV round-trip allowance (observed .0250000059605). Total completed/started input gradients were9,608; no hidden rerun or extra decode occurred.

The conservative closed single-job charge is **629.728902675997 seconds (0.174924695188 GPUh)**, below792seconds. It is the maximum of all closed clocks including the outer wrapper; nested phases are not added again. final_cost_reconciliation.json records why its629.728902676s is larger than launch.time629.60s and internal628.128716s.

The released code/config snapshot remained unchanged. New post-exit analysis/validation scripts only read artifacts and perform CPU bookkeeping, with no model inference or CUDA context. They do not change the scientific configuration. Historical sigma0 used GPU1 and achieved423/431outer iterations; this run used GPU2 and achieved482/478. The two development pairs were not randomized or held out. This result is an optimization competence diagnostic for ZQ-inspired-local-v1, with no claim about victim transfer, faithful published ZQ reproduction, or advantage over the author method.

No automatic tuning or further GPU experiment follows this result.

Reproduce CPU validation/report with:

```
PYTHONDONTWRITEBYTECODE=1 $WORKSPACE/TriShardBench/.venv/bin/python -B validate_results.py
PYTHONDONTWRITEBYTECODE=1 $WORKSPACE/TriShardBench/.venv/bin/python -B analyze_results.py
```
