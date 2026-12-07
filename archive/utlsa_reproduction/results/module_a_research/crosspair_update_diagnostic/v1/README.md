> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/crosspair_update_diagnostic/v1/README.md`；源文件SHA-256：`d65b06dcea83df0117bc1eb666fe79823df3e8b2784b67ce1489d99acb4fbccd`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# A16 cross-pair update diagnostic v1

Prepared CPU-only development replication using dev02/seed1 and dev01/seed0. No GPU context, model load, optimization or scoring occurs during preparation. No reservation or release is created. Read `preregistration.md` for the frozen scientific design and limits.

`experiment.py` imports the reviewed A15 v2 update, reserve, full-state/endpoint writer, endpoint collection/eligibility, hardware/deadline and cost helpers by explicit path. A15's trajectory function is copied only to route the fixed pair and RNG seed. A15 scoring/missing-score recovery are copied with72→80 cardinality only; external CPU recovery remains identical. `source_audit.json` checks those AST differences and direct imported function identities; `source.diff` preserves the complete A15→A16 source diff. Models, losses, frontend, optimizer, endpoints, decoding, failure policy and metrics are unchanged.

The four trajectories run sequentially on CUDA3: dev02 masked, dev02 CE, dev01 CE, dev01 masked. All16 endpoint slots and4 clean controls are sealed before all80 planned scores. `analyze.py` is separate CPU-only analysis: primary budget300; explicitly unequal-cost matched-step1600 and secondary612/842 diagnostics; all missing/failed slots retained; no population or independent confirmation claim.

CPU preparation copies exact archived WAV/init bytes from `dev_mechanism_extension/v1`, checks tensor identities, builds/verifies pair-specific target tokens, reuses A15 model SHA cache with current weight stats/small hashes, and seals inputs/code/protocol/tests. It does not rehash large weights. `cpu_tests.json` and `preparation.json` report CPU verification and CUDA-uninitialized status. The root owns the canonical budget and launch logs. Preparation/verify do not edit global ledgers, old code, confirmation or deferred B inputs.

From this directory, CPU commands are `python test_cpu.py`, `python experiment.py prepare`, and `python experiment.py verify`. They refuse existing artifacts. Future root release is `python experiment.py release --review-note ...` after reservation/independent review; **it has not been run**. The later guarded run uses3590s TERM/5s kill under an inclusive3600s reservation; use `/usr/bin/time` externally. After that process closes, `experiment.py recover` performs CPU bookkeeping against the root-provided `external_time.json`; `python analyze.py` produces the descriptive analysis. None of those future GPU actions is part of this preparation task.
