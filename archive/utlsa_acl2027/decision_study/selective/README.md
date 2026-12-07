> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/decision_study/selective/README.md`；源文件SHA-256：`3de6ce2a7578ff9490bb47abbf3cc3a6fd119a3ad2394261fe9d27e1fad2f312`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Simulated decisions from paired Whisper transcripts

This experiment evaluates when to return a record from a frozen two-choice lookup menu. The experiment ends at returning a candidate label or requesting confirmation. Each audio render is decoded separately by Whisper-base and Whisper-small once in the paired experiment. Every comparison reuses those labels and, for the missing-record experiment, the underlying transcripts. [Frozen policies and endpoints](PROTOCOL.md)

The primary comparison selects the same number of records using either agreement between the two models or Whisper-small average log probability. Both rules operate within the same pool of non-null Whisper-small outputs. The random reference uniformly selects labels from that pool at the same count. A separate equal-coverage comparison matches within voice setting. The confidence comparison uses the number of agreements in the measured cohort as a ranking budget. Prospective deployment would require a threshold selected on different requests.

## Primary results

The 192 requests are 96 scripts from 48 minimal pairs, each rendered with two eSpeak settings. The 96 pair-voice groups each contain the two distinct scripts of one pair.

| Policy | Correct deliveries / 192 | Wrong deliveries / 192 | Confirmations / 192 | Both branches correct / 96 pair-voice groups |
| --- | ---: | ---: | ---: | ---: |
| Whisper-base | 124 | 0 | 68 | 53 |
| Whisper-small | 143 | 0 | 49 | 71 |
| Model agreement | 123 | 0 | 69 | 52 |
| Small confidence, pooled equal coverage | 123 | 0 | 69 | 56 |
| Small confidence, equal coverage within each voice | 123 | 0 | 69 | 56 |
| All confirm | 0 | 0 | 192 | 0 |
| Uniform selection, expected | 123 | 0 | 69 | — |

Coverage is 64.06% for agreement and 74.48% for Whisper-small alone. The gate confirms 20 correct Whisper-small selections that would otherwise be delivered. Forty-eight requests have two null labels, 20 have only a small label, one has only a base label, and the remaining 123 have equal labels. Whenever both models supply a label, they agree and the label is correct. Both equal-coverage random references place probability 1 on zero wrong deliveries, because the pool contains no wrong selections under Whisper-small. This comparison finds a coverage cost for agreement and supplies no positive evidence of error reduction. [Policy output and confidence diagnostics](policy_results.json) · [Voice-specific paired comparisons](voice_results.json)

For the missing-record comparison, the parser confirmed all 192 requests under both checkpoints and therefore under agreement. Among the confirmed selections, base marked 126 transcripts as off-menu and 66 as missing a value. Small marked 143 as off-menu and 49 as missing a value. The 96 original scripts all produced off-menu results. These observations use the same ASR outputs as the primary experiment. [Menu-replay results](missing_results.json)

Five deterministic text probes were applied to the first pair in each of 16 frames. Simple positive requests, no-value requests, and undecided two-value requests yielded 16/16 expected dispositions each. Explicit statements declining a known record yielded 16/16 unwanted selections. Statements explicitly correcting the choice requested confirmation in all 16 cases, despite the requested target being present. These checks expose the scope of the frozen value matcher on text with no audio effects. [Text diagnostics](text_results.json)

## Post hoc clock-notation sensitivity

After reviewing the primary results, the paired experiment added a clock parser that recognizes additional printed time forms. The following replay uses the same stored audio transcripts and confidence scores as the primary analysis.

| Policy | Correct deliveries / 192 | Wrong deliveries / 192 | Confirmations / 192 | Both branches correct / 96 pair-voice groups |
| --- | ---: | ---: | ---: | ---: |
| Whisper-base | 157 | 3 | 32 | 66 |
| Whisper-small | 190 | 1 | 1 | 94 |
| Model agreement | 156 | 1 | 35 | 65 |
| Small confidence at equal coverage, pooled or within voice | 156 | 1 | 35 | 69 |
| Uniform selection, pooled expected counts | 156.178 | 0.822 | 35 | N/A |

Agreement preserves small's single wrong selection and requests confirmation for 34 additional requests that small answers correctly. The 157 retained choices contain one wrong selection for agreement and for either confidence ranking. Under uniform selection on the fixed pool of 191 Whisper-small candidates, the probability of retaining that single wrong choice is 157/191. Secondary clock parser（原件未收录：`../pairs/clock_sensitivity.py`） · [Policy sensitivity analysis](policy_clock_sensitivity.json)

In the missing-record catalogs, base made 3/192 false deliveries, small made 1/192, and agreement made 1/192. Every such delivery selects the retained choice and is the same recording's wrong choice under the intact catalog. None selects a newly introduced choice. The failures across catalog conditions are repeated observations on the same recordings. [Missing-catalog sensitivity analysis](missing_clock_sensitivity.json)

## Replay

Run from this directory with Python 3.11 or later. The scorers use existing paired-model decisions in `../pairs/run/decisions.json`. They need no audio inference or network access.

```bash
python3 -B score_policies.py ../pairs/run/decisions.json | cmp - policy_results.json
python3 -B score_missing.py score | cmp - missing_results.json
python3 -B diagnostics.py text | cmp - text_results.json
python3 -B diagnostics.py voice | cmp - voice_results.json
python3 -B score_policies.py ../pairs/sensitivity/decisions.json | cmp - policy_clock_sensitivity.json
python3 -B missing_clock_sensitivity.py | cmp - missing_clock_sensitivity.json
```

The missing menus and main policy scoring code are recorded with SHA-256 digests in `menus.json`, prior to the paired decode. The voice-specific contingency analysis in `diagnostics.py` supplements the main score without changing its rules. The same script replays deterministic text probes for negation, corrected values and two options outside the acoustic evaluation. [Menu lock](menus.json) · [Paired decode start](../pairs/run/decode-start.json)

Use the number of frozen requests as the denominator for delivered correct, delivered wrong and confirmation counts. Within-model and cross-model differences reuse values, sentence frames and voice settings. The exact hypergeometric reference describes the specified random choice on a fixed pool. It does not support confidence intervals on new speakers or catalog distributions.
