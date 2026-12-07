> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/fixed_updates_2000/planning_evidence/search_commands.md`；源文件SHA-256：`8850a690c051a58d5e1c8f43960e5a1d50b1059360d8289296d24263ab08507f`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Bounded source-check commands

Executed from `$WORKSPACE`. These searches only read
authorized local text/metadata. The completed `recompute.py` command in README
records exact source SHA256 for the selected evidence; it does not read audio
or tensor state contents. The thesis search reads only one document XML.

```bash
rg -n '(1800|2500|greeting)' \
  utlsa_reproduction/results/module_a_research/independent_review_a9.md \
  utlsa_reproduction/results/module_a_research/independent_review_a10.md \
  utlsa_reproduction/results/module_a_research/goal_review_20261128/prior_execution_contract.md | head -35

rg -n '1800|4/6|六|six' \
  utlsa_acl2027/results/module_a/table_trace.md \
  utlsa_acl2027/results/module_a/README.md \
  utlsa_acl2027/audit/README.md VoiceAssistantSecurity/证据核对.md \
  utlsa_reproduction/README.md utlsa_reproduction/experiment_log.md --max-count 15

sed -n '1,110p' utlsa_reproduction/results/module_a_research/dev_mechanism_extension/v1/README.md
sed -n '1,140p' utlsa_reproduction/results/module_a_research/update_budget_diagnostic/v2/analysis_v1.md
sed -n '1,120p' utlsa_reproduction/results/module_a_research/crosspair_update_diagnostic/v1/analysis.md
sed -n '1,150p' utlsa_reproduction/results/greeting_eps0025_s2500_r1_retry/README.md
sed -n '1,80p' utlsa_reproduction/results/greeting_eps0025_s2500_r1_retry/exploratory_steps/table.md
sed -n '1,165p' tri-crossinject本科毕设版/AudioTransferAttack/adv_experiments2/master_summary.txt
sed -n '1,90p' tri-crossinject本科毕设版/AudioTransferAttack/adv_experiments1/experiment_summary.txt
```

Initial location guesses `module_a_research/greeting2500_diagnostic/` and the
retry `exploratory_steps/README.md` did not exist. Searches were redirected to
the actual greeting retry README/table/analysis; no missing files were inferred.
No source simultaneously supporting1800 updates,4/6 large-v3 successes and six
independent pairs was found within this bounded scope. This is not proof that
no external publication ever reported such a number.
