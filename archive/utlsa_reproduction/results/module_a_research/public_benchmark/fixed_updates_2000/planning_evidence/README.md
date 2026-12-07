> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/fixed_updates_2000/planning_evidence/README.md`；源文件SHA-256：`d91a5aebec87d1ccca4c463de467f17be8697736b427c37428a4a7bbd3b045f0`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Bounded historical evidence and time planning

`reports/v1/` is an immutable CPU-only snapshot of 42 original public-development
trajectory progress/checkpoint metadata records and the bounded historical
“about1800 updates,4/6 transfer successes” source check. Its JSON SHA256 is
`18da03361dd9958bb01161990ebbdf0e4dba1055e0a369188f9ccaa20c2b4246`.

The root's newer execution contract is recorded in
`execution_difference_addendum.md` and its JSON companion. **That addendum
supersedes v1's budget formula, shared-job allowance and new-query count.**
No future timing or cap is established by v1. Root will measure six anchors
before assigning comparator budgets.

The original CPU command, from this directory, was:

```bash
/usr/bin/time -q -f '{"elapsed_seconds":%e,"exit_code":%x,"user_seconds":%U,"system_seconds":%S}' -o cpu_recompute_v1.json python3 -B recompute.py --out reports/v1
```

The external measurement was0.40s elapsed,0.35s user,0.04s system. This is CPU report
work, not GPU-associated execution. No model, waveform or tensor state was
loaded. Original WAV/state SHA values were copied from original committed
metadata, not independently rehashed here.

For an independent recomputation of the **superseded planning snapshot**, choose
a new output path, for example `python3 -B recompute.py --out reports/recheck-001`.
The script refuses overwrite and writes only below this directory. This command
does not implement or authorize the latest execution stage. `command.json` and
`input_sha256` in the report preserve exact inputs and the original command.

No external literature source has been identified for the remembered4/6 claim.
The report does not guess an attribution. Its bounded local evidence check
preserves nine original transfer-result JSONs, the six CE/proxy cells, A15/A16,
greeting1800–2500 and existing audit/thesis-table provenance. No old audio was
read and no new public/test/confirmation data was sampled.
