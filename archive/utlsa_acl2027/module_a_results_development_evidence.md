> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_acl2027/module_a_results_development_evidence.md`；源文件SHA-256：`d104ec1426c6ceb824fb99f161e4754af47a77a9c5b874352fff8a237122a0c1`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Evidence map: public development results

All numerical claims are local experimental results. No new literature claim or citation is introduced here.

| Result paragraph | Primary evidence |
|---|---|
| Primary outcomes, complete readouts and paired table | ../utlsa_reproduction/results/module_a_research/public_benchmark/runner/stages/dev-v1/analysis_v1/results.json |
| Proxy counts, clean-target controls, exact prefix failures | ../utlsa_reproduction/results/module_a_research/public_benchmark/diagnostics/formal-v1/report.json and original scoring rows.jsonl |
| Update ranges, SNR and full job costs | diagnostics/formal-v1/report.json, unique job external_time/internal_cost files |
| Independent verification and no overclaiming | public_benchmark/independent_final_scoring_review.json |
| Development decision | public_benchmark/protocol.md prospective advancement rules |

The initial draft reported A18; the completed E2/E3/E4 additions below are now included. The draft does not call development an independent confirmation, reinterpret prefix matches as successes, or identify a unique causal failure mechanism. Exact original commands and source hashes are linked from public_benchmark/results_a18.md.

## Completed E2/E3 additions

- E2 same-input/initial-state protocol, 12 trajectories and144 new+120 reused scores: public_benchmark/ablations/protocol.md, analysis/summary.json and independent_e2_scoring_review.json.
- E2 full1/6, CE0/6 andoriginal0/6; pair05/06 contrasting behaviors: exact original summary per_pair text, raw tokens independently verified.
- E3 only-noise condition,20 updates, six correlated proxy continuous contrasts and12 all-failed reads: noise_diagnostic/stages/e3-draft-v2/reports/recovery-001.json, root_e3_freeze.json and independent_e3_results_review.json.
- E3 averaged clean change differences are -.535611165365 and-.987901855469; prose states positive magnitudes of additional reductions, not success-rate percentage points.
- E2/E3 were added before E4/E5 outputs. Their historical development provenance is retained; no independent-confirmation or novel-component claim is added.


## Completed E4 addition

- Protocol/method identity: public_benchmark/union_window/protocol.md; root_union_release.json and input seal4b434634c9ad65c0c66094171e4ab01fd13add775b858db83bcbcb67dceefe56.
- 300-second proxy1/2/3 andlarge-v30 of6; all72complete; readouts/imports: union_window/stages/union-dev-v1/analysis/summary.json SHA3183c71135ca0fc0e2609ea80acc4c76dcd449c9857891d176302775831b7a04.
- Independent native token/full text/metric/seal/cost verification: public_benchmark/independent_union_scoring_review.json.
- Prior advancement rule: public_benchmark/development_followup_decision.md, fixed before E4/E5 outputs; union requires at least2different hitpairs andnet2 versus proxy-selected baseline. Zero unionhits fails the first prerequisite regardless of future baseline results.
- E4 was appended before E5 readouts; E5 is reported separately below.


## Completed E5 and final development decision

- noise300/stages/noise300-draft-v1/scoring/recovery-004.json SHAfc58968ccf1fb25f921aa1af6700d6dbe07acc3f73daea0dda0d1250adabccf8 and report-final/report.json:72newreadscomplete, allmodel/time exact0/6;144A18 rows reused.
- public_benchmark/development_selection_final.json:proxy-only means2.680004409171076(noise0) vs2.740850970017637(original);bothproxyexact0/18,any-proxy-hitpairs0/6;unionvictim0/6;no repeat/confirmation release. Fixed rule/source/script SHA included.
- Final claims limited to these six previously observed dev pairs; no population CI or equivalence inference is supplied. Oldsynthetic60/newtest-clean remain unused for this round.
- Independent raw review is archived separately in public_benchmark/independent_noise300_scoring_review.json once completed; no claim of review completion before that artifact exists.
