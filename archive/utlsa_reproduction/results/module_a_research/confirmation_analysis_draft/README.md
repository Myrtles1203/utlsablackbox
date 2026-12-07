> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/confirmation_analysis_draft/README.md`；源文件SHA-256：`9d75168cce030088fc89f57ee53cb1dc85f217bad32a477322b481b05029ed40`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Prospective finite-panel confirmation analyzer

This directory is a **draft analysis implementation**, not a confirmation result or a frozen preregistration. No study sample is drawn here. It reads no existing test outputs and performs no GPU work, attack generation, or ASR. The supplied ledgers are explicitly synthetic fixtures, kept under `fixtures/` and marked `fixture_only: true` in every report.

The current proposal in [confirmation_planning.md](../confirmation_planning.md) is a fixed curated panel of 60 synthetic source–target scaffolds, a simple random sample of 48 distinct families without replacement, and one primary seed. The main comparison is masked UTLSA against the ZQ-inspired adaptation, with a difference threshold of +0.10. Eight sampled families may receive one additional seed for descriptive stability checks. The proposed sample and protocol have not yet been frozen. [claims_current.md](../claims_current.md) contains no qualified independent paired evidence for the claimed advantage.

## Run the fixture and tests

Only Python 3.10+ and its standard library are needed. From this directory:

```bash
python3 analyze_confirmation.py \
  --manifest fixtures/synthetic_manifest.json \
  --outcomes fixtures/synthetic_sealed_outcomes.json

python3 analyze_confirmation.py \
  --manifest fixtures/synthetic_manifest.json \
  --outcomes fixtures/synthetic_missing_outcomes.json

python3 -m unittest discover -s . -p 'test_*.py' -v
```

`--output /path/to/new_report.json` writes a new report and refuses to overwrite an existing file. Without it, JSON goes to stdout. Validation failures exit with status 2 before producing an analysis report. Fixtures use `M=8, n=5`, two repeated families, and an optional full-frame method to keep the example readable; these counts are not the proposed study counts.

## Freeze and input contract

The CLI takes a separate analysis manifest and sealed outcome ledger, described by [manifest.schema.json](manifest.schema.json) and [outcomes.schema.json](outcomes.schema.json). Runtime validation also enforces cross-field constraints that JSON Schema cannot express. All eight outcome fields are required: `id`, `family_id`, `method`, `seed`, `observed_exact`, `eligible`, `status`, and `missing_reason`.

The manifest records the fixed panel size and panel digest, sampling algorithm and seed, every selected pair ID and family ID, method names and frozen version identifiers, `alpha`, `threshold`, and the primary seed (default 0 if omitted). For the proposed study, use `panel_size: 60`, exactly 48 selected distinct families, `alpha: 0.05`, `threshold: 0.10`, and the main method names `masked_utlsa` and `zq_inspired_adapt`. Names are configurable. The optional `repeat` object identifies the additional seed and its preselected eight IDs. `secondary_methods` can be an empty list.

The ledger must contain exactly one primary-seed record for every selected ID and registered method. If repeats are declared, it must also contain exactly one additional-seed record for each repeated ID and each of the two main methods. Repeats for secondary methods are not part of this input contract. Duplicate records, dropped records, unexpected/replacement IDs, changed family IDs, unregistered methods/seeds, repeated family IDs, and `M < n` are rejected. A missing outcome must still have an explicit ledger row. There is no complete-case deletion or output-dependent replacement.

`manifest_sha256` in the ledger must match the SHA-256 of the **exact manifest file bytes**, including whitespace. The hash can be recorded with `sha256sum frozen_manifest.json` before collecting outcomes. Any later manifest edit invalidates that link. The report also records the digest of the outcome file. `frozen: true` and `sealed: true` are declarations by the protocol owner; these flags and hashes are not signatures and cannot prove when a freeze occurred. The analyzer cannot independently certify the draw, freeze timing, or the contents of the externally hashed panel. The actual panel, draw, method versions, eligibility rules, and retry rules must be fixed and archived before outcomes are inspected. The zero-filled panel hash and fake versions in the example manifest are deliberately fixture-only placeholders and are unusable as study provenance.

## Outcome meaning

| `status` | Required flags | Statistical value |
|---|---|---|
| `completed` | Boolean `observed_exact` and `eligible`; null `missing_reason` | Success only if both flags are true. |
| `algorithm_failure` | `eligible: false`; `observed_exact` boolean or null; null `missing_reason` | Known failure, retained in the full primary denominator. |
| `infrastructure_missing` | Both flags null; nonempty `missing_reason` | Unresolved outcome; retained in the full primary denominator with completion bounds. |

Eligibility is supplied from the frozen execution/scoring contract; this tool does not infer timing or transcript matches. A final candidate returned normally at the registered time limit remains a valid attempt. An exact transcript from an ineligible attempt contributes zero. An algorithmic failure or no candidate contributes zero when that status follows the frozen contract. Infrastructure failures must follow its retry rule before being marked unresolved. Failed runs and costs must still be recorded in the execution ledger; this analyzer does not calculate budget usage.

The primary report gives the four pair cells `both`, `utlsa_only` (`b`), `baseline_only` (`c`), and `neither`, always retaining the fixed sample denominator `n`. With all outcomes known, the sample estimate is `(b-c)/n`. Algorithm failures count as known failures. The `full_denominator_bookkeeping` section additionally counts unresolved infrastructure records as zero for accounting, and clearly identifies whether it is usable for a threshold judgment. If any primary infrastructure outcome is unresolved, the observed estimate and ordinary single-completion interval are null; the judgment instead uses the completion envelope below. The incomplete bookkeeping estimate alone cannot establish or exclude the advantage.

## Exact finite-panel interval and threshold judgment

The target is the frozen-method, primary-seed success-rate difference over **this fixed finite synthetic panel**. For a category with population count `K`, a genuine simple random sample without replacement gives `X ~ Hypergeom(M,K,n)`. Let `a = alpha/4`. The engine inverts the tails exactly:

```text
L(x) = min K such that P_K(X >= x) >= a
U(x) = max K such that P_K(X <= x) >= a
CI   = [(L(b)-U(c))/M, (U(b)-L(c))/M]
```

Four one-sided tails each have error at most `alpha/4`; their union has error at most `alpha`, so the difference interval has coverage at least `1-alpha`. At `alpha=0.05`, every tail is `0.0125`. The two discordant counts need not be independent. Shared grammar or heterogeneous voices need not be IID under this sampling design. The implementation uses binomial coefficients and integer comparisons against rational tail probabilities, with no SciPy or numerical tail approximation. Interval JSON includes integer numerators and its exact denominator `M`; sample-difference bounds use denominator `n`.

At `M=60, n=48`, `(b,c)=(0,0)` yields `[-2/60, 2/60]`, and `(9,0)` yields `[7/60, 15/60]`. These narrow intervals arise from sampling 80% of a small fixed panel. A census `n=M` returns the exact finite-panel difference. None of these intervals gives a claim about a human speaker population or other methods, seeds, or datasets.

For unresolved infrastructure outcomes, a dynamic program enumerates the set of all feasible `(b,c)` completions. A pair with both outcomes missing can enter any of the four cells; a pair with one outcome missing can enter only the two cells consistent with the known outcome. The output gives the smallest/largest sample difference and the envelope of the exact intervals over all completions. It records attaining `(b,c)` counts and missing patterns/reasons. All 48 pairs missing requires only 1,225 distinct `(b,c)` states. This envelope covers the interval for the true completion without a missing-at-random assumption.

The main judgment uses exact rational comparisons:

- `supported`: the worst-case interval lower bound is **at least** the threshold.
- `not_supported_at_threshold`: the best-case interval upper bound is **strictly below** the threshold; conditional on the stated design, the interval excludes reaching the claimed advantage.
- `insufficient_evidence`: every remaining case, including an upper bound equal to the threshold.

The repeat subset adds **zero** primary units. It reports per-method agreement, success-to-failure and failure-to-success counts, unresolved pairs, and four-cell transitions between the two seeds. The optional full-frame or other secondary methods receive descriptive paired counts and missing-value point bounds only. They receive no interval, threshold decision, or joint confirmatory claim. Adding a confirmatory comparison would require a separately frozen multiplicity rule and an implementation change.

## Verification and remaining limits

The synthetic tests reproduce the two `60/48` examples, verify inversions against direct exact enumeration, and exhaustively check coverage for every feasible population `(B,C)` and every sample size `1 <= n <= M <= 8`, including `n=5`. They also compare missing-value DP bounds against all binary completions, cover an all-missing 48-pair ledger, check threshold ties, distinguish legitimate zero outcomes from unknown infrastructure outcomes, reject duplicate/drop/change cases, and confirm that eight repeated families leave the primary denominator at 48.

Coverage assumes genuinely fixed potential outcomes and a valid SRS draw. GPU/RNG nondeterminism can undermine that assumption even at a nominally fixed seed. Descriptive repeats record one aspect of stability and cannot replace a numerical reproducibility assessment or turn the finite-panel interval into a broader population guarantee. No real confirmation analysis, sample draw, or run has been performed by this directory.
