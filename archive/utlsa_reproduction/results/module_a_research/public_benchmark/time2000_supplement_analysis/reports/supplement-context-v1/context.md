> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement_analysis/reports/supplement-context-v1/context.md`；源文件SHA-256：`fa33bb6cfeffb1ccf8aad344037f0dc5ec1a7fee4c0fc8b8af62de8c587412f9`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

Six known development pairs; exploratory supplement selected after the negative primary result. No CI, formal+10pp gate or new independent N.

|method|1000-anchor|1500-anchor|1800-anchor|2000-anchor|
|---|---:|---:|---:|---:|
|utlsa|0/6|1/6|0/6|0/6|
|full_frame|0/6|0/6|0/6|1/6|
|ce_sum|0/6|0/6|0/6|0/6|

CE joint three-proxy counts are4/4/5/4 of6; its victim count remains0 at every cut. Full-frame's sole final hit is pair05: ` Several hikers rested near the old stone bridge.` Original UTLSA adds a long continuation on that pair. Full-frame is1/6 with0 shared and1 full-only hit against UTLSA at the final cut; CE and UTLSA are both0/6 there. Raw-string equality is whitespace/punctuation sensitive and is retained separately in the48-row WER table.

All96 repeated UTLSA outputs match prior text/tokens/hit. The original primary remains UTLSA0/6 versus RGE0/6; UTLSA's temporary1500 pair02 hit cannot replace its2000 endpoint.

New supplement13 unique jobs: 18430.527242693977s (5.119590900748GPUh); CPU user 7460.600727s/system 112.207934s. Shared scoring 146.303453906003s is not allocated to methods. Bound historical union44 jobs: 49997.358539289024s (13.888155149803GPUh), without recharging old optimization. Root conservative settled budget is separately21.27/24global and14.08/15public, remaining2.73/.92GPUh, reservations0.

Full-frame03 GPU2 external-process start to close is approximately 80.45s (process start has1s resolution); direct first-observation-to-close is 73.54s. CE03 started 281.35s after the first CE job; observer wait was 372.919013s with0 extra GPU charge. These facts and shared I/O prevent a pure algorithm throughput interpretation.

supported descriptive: CE has joint three-proxy hits4/6,4/6,5/6,4/6 across four cuts and0/6 large-v3 at every cut: proxy joint attainment is insufficient on those observed known dev pairs. Full-frame has one2000-anchor-time exact victim hit on pair05 with all three proxies hit; its output removes the long extra continuation present for original UTLSA on the same pair. All96 same-byte UTLSA repeat readouts preserve raw text, native tokens and hit outcomes in this scoring comparison.

not supported: A broad full-frame transfer advantage or an independent confirmation claim: only one known pair hits, after adaptive method selection. An isolated padding or information-source mechanism: equal allowed time leaves different steps, histories, CE representation/decoder computation and timing variation. A pure GPU throughput ranking: historical prefixes, mixed220/300W devices, shared fsync and observed external contention remain.

insufficient: No independent sample or seed replication; N6 known development pairs. No population CI or formal+10pp decision. UTLSA's1500 pair02 hit and full-frame's2000 pair05 hit are distinct offline observations, not interchangeable primary endpoint or a combined2/6 method. Original primary UTLSA versus RGE remains0/6 versus0/6 at2000; this supplement does not rewrite it.

The72-row endpoint CSV retains exact saved updates, time allowance, candidate ACK time, state SHA, SNR and Linf. The12-row calls CSV retains logged event counts, including unsaved/partial tail work; backward_started does not prove backward completion. All raw strings/WER remain in the288-slot report/CSV.

Recompute driver command from report:

```bash
cd $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement_analysis
$WORKSPACE/TriShardBench/.venv/bin/python3 -B driver.py analyze --out reports/NEW_UNIQUE_NAME --canonical $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/time2000_supplement/stages/supplement-dev-v1/scoring/recovery-004.json --canonical-sha256 0e5d3d94f235d74fcf65a1b656f1b37c753be2e64abe6357949ebde18e2b555d --candidate-seal-sha256 3bd71bf9b8e9fd96543a2e71b4ea9aa2a1ee6982aa71b234875a3b6c7b879da2 --root-cost-context $WORKSPACE/utlsa_reproduction/results/module_a_research/public_benchmark/A23_budget_final_gpu_closed.json --root-cost-context-sha256 3f255a60c6e4daf6f9d5d2bd857abac544a7e5ec4692a40f235e8391afb2847b
```
