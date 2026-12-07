> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/confirmation_statistics/revision/budget_status_20261128/README.md`；源文件SHA-256：`1e084722ca57ddbb28282ccf3026d9c9512498b3f3f4f5b7ba048295f3cbdd79`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Budget/status classification clarification — draft, not frozen

The independent review identified ambiguity in the former wording that listed
normal budget exhaustion as a known failure. The prior complete protocol is
preserved byte-for-byte in `protocol.before.md` (SHA256 `56956b39c59e6aa760891d6145a42122e95fdc9aa16614e216727a9431aeba02`).
The revised protocol SHA256 is `8bf3a7276839123a018d909f9bc0f9666f265de1de4a1604924ec96172e9d555`.

The clarified import boundary is: a qualified sealed endpoint/candidate plus a
complete final readout is `ok`, including normal 300-second completion with
`reason=registered_budget_exhausted`; a method numeric/capacity failure, or
exhausted budget without a qualified endpoint/candidate, is `known_failure`;
a qualified candidate with an incomplete/missing readout is `infra_unknown`.
The upstream mapper must establish these conditions from sealed run evidence.
The analyzer trusts supplied status and never classifies from reason alone.

`cr2.py`, `analyze_confirmation.py`, and `validate_cpu.py` are byte-identical to
full validation-v3. Existing synthetic fixtures use numeric known-failure,
external-kill or incomplete-readout statuses and needed no change. No math,
method threshold, input schema, or real data changed. Original author-R and
simulation evidence is preserved; it was not rerun for this prose correction.

`validate_status_boundary.py` adds five CPU-only synthetic cases using the
same reason string with different pre-mapped statuses/readout conditions,
plus a missing record. It verifies full-N unknown bounds, an insufficient
main result for incomplete readout, and that matching partial text cannot
turn unknown into a hit. It does not implement or certify the external mapper.
See `status_boundary_validation.json` for input cases, hashes and measured
CPU time. The first development run used bitwise float equality for the bound;
the focused assertion was corrected to an absolute 1e-15 rounding tolerance,
then all five cases passed. No main implementation change was needed.

The statistical sparse gates and the entire protocol remain draft/unfrozen.
GPU=0; no real test download, selection, ASR scoring or scientific claim.
