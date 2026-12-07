> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/fixed_updates_2000/planning_evidence/reports/v1/report.md`；源文件SHA-256：`ebd9378852444f847ea5a19e044205168702cc90608493a5059dd792fdfab6f3`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Equal-time continuation planning evidence

CPU-only estimates from closed A18/E2/E4/E5 raw progress, not new measurements or a reservation. Latest scope supersedes fixed2000 updates for every method.

For each pair, UTLSA reaches2000 updates; all seven methods receive that pair's same measured cumulative trajectory time. All six pairs are retained. Old stages stay immutable.

|pair|saved UTLSA updates|estimated cumulative tau (s)|UTLSA additional (s)|
|---|---:|---:|---:|
|public-dev-01|473|1248.402|953.058|
|public-dev-02|456|1283.733|990.091|
|public-dev-03|473|1246.846|951.580|
|public-dev-04|441|1338.057|1043.997|
|public-dev-05|468|1255.040|959.751|
|public-dev-06|530|1110.223|814.840|

|scope|additional trajectory GPUh|+10% and0.10h shared allowance|+15% and0.10h|
|---|---:|---:|---:|
|primary_utlsa_rge|3.177211|3.594932|3.753793|
|all7|11.125336|12.337869|12.894136|

All7 sensitivity: whole-trajectory slope 11.141527h; last200–300s slope 11.015940h. Central all7 plus10% and0.10h requires 1.057869h above the parent-reported11.28h stage remainder, with 0.752131h below its13.09h global remainder. These are planning arithmetic, not cap approval or a confidence interval.

Rates include normal full-state saves. Resume setup is estimated from original setup, not measured. The0.10h shared allowance assumes grouped jobs and one final scoring phase; more jobs/endpoints need more. Four cards shorten wall time but do not divide GPU-hours. Old tail work remains previously charged.

The per-method CSV retains all42 original states/provenance. New final endpoints imply48 decodes for UTLSA+RGE or168 for all7 (four models), assuming only one new endpoint per trajectory; old reads and clean controls can be reused with zero additional queries.

Historical claim: no bounded local source substantiates 'around1800 updates,4/6 transfer successes on six independent pairs'. Confirmed neighbors:

- Legacy `output_transfer_local`:4/9 word-sequence matches,0/9 raw matches, one source-target pair,1500/2000/2500/3000-step configurations; proxies base/small/medium and declared victim large-v3. Algorithm execution-version binding remains unresolved.
- `dev_mechanism_extension/v1`:4/6 is decoder CE on proxy small; three pairs×two seeds,478–663 updates. Same arm large-v3:0/6. Masked large-v3:1/6.
- Greeting1800–2500: all15 saved checkpoints fail large-v3, one trajectory/pair. It does not show success at1800.
- A15: one existing pair and repeated trajectories at612/842/1600. A16: two existing pairs; both arms fail large-v3 at1600. Neither is a six-pair result.
- Thesis table5-9 has five condition-level rows and missing attempt denominators; its XML contains no1800,4/6,66.7 or66.67 string. Old grid's1800 is one condition, with six conditions sharing one source-target pair; associated grid configurations name other ASR families.

No external reference was identified; whether the remembered claim came from external literature remains unknown. Exact files, source SHA256, nine legacy records, six CE cells and boundary of the local search are preserved in report.json. No waveform/model/state tensor or test-clean data was read.

Already calculated fixed2000-for-all rates are retained only in explicitly `superseded_*` JSON fields; they are not the active plan.
