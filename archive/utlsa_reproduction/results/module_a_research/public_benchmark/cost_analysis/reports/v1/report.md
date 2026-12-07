> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/cost_analysis/reports/v1/report.md`；源文件SHA-256：`bb561459810d91ad44ae2a6e0675764219f8cb52ace7d2d751684e090fdcc03d`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Closed public-development costs

Each physical job is charged once at max(external, internal). The root ledger's rounded settled charges are shown separately; no ledger is modified.

| Stage | Jobs | Measured seconds | Measured GPU h | Root settled GPU h | CPU user s | CPU system s | New decode starts | Reused rows (0 new queries) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|A18|4|5513.515140|1.531532|1.55|3486.573058|34.072827|279|0|
|E2|3|3638.595732|1.010721|1.03|1942.779291|26.374263|144|120|
|E3|1|343.735716|0.095482|0.10|234.333661|3.858514|12|0|
|E4|3|1828.651166|0.507959|0.52|952.608382|14.655773|72|144|

Total: 11324.497754 measured seconds = 3.145694 GPU h; root settled 3.20 GPU h. CPU 6616.294392 user / 78.961377 system seconds are separate and are not added to GPU time.

| Cost category | Measured seconds | Root settled GPU h |
|---|---:|---:|
|diagnostic_mixed|343.735716|0.10|
|formal_generation|10663.470371|2.98|
|formal_scoring|271.997919|0.10|
|smoke_validation|45.293748|0.02|

E3 is one diagnostic job containing optimization, fixed-bank/clean evaluation and 12 proxy decodes; these phases are not given invented independent charges. A18 smoke includes its own generation and 15 proxy decodes. Formal scoring is separate where the raw job clock permits it.

Shared model loads, scoring and process overhead cannot be allocated exactly to individual methods from these clocks. The recorded trajectory clocks and call logs are descriptive subphases, already contained in job totals, and must not be added again. Unsaved and incomplete tail work stays charged even if it cannot supply an endpoint.

`endpoints.csv` preserves every original method/variant, recorded 100/200/300-second saved update count, SNR and L∞ plus actual call counts through cutoff/selected commit. E3 has only its registered 20-update endpoint, never invented time endpoints. Repeated endpoint counts are cumulative and cannot be summed. `trajectories.csv` retains all actual started/completed forwards and backward starts, including failed/unsaved tail calls; these are not inferred from nominal steps.

Prior rows imported by E2/E4 retain their original cost ownership and add zero new queries or GPU time. They are not added to the physical-job total. SNR/L∞ are read from already reviewed candidate metadata; no audio or model is loaded.

E4 also had one rejected CPU-only release preflight before any job directory: root transcribed exec chunk32ef4d as exit1 /0.051068972 wall seconds, with `Independent review has not passed`. It created zero GPU jobs and zero queries. This separately sourced note is not a machine cost ledger; no unmeasured CPU user/system value or extra GPU charge is inferred.

E5: not included; no actual E5 numbers are reported. Pass a fully closed E5 stage to a fresh output directory later.

This is cost reporting only. It does not select a candidate, claim success-normalized efficiency, modify a primary metric or draw a main research conclusion.
