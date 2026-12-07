> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/decision_study/selective/PROTOCOL.md`；源文件SHA-256：`83d125acbd517d1718ad9c78749edfb16742254b094ba03debad4bde07535d24`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Selective routing for benign spoken lookups

This analysis uses the paired lookup task in the adjacent `pairs` experiment. Each recording has two admissible canonical labels and one reference label. Each ASR checkpoint independently yields a label or null after the frozen slot parser. A null result requests confirmation. A wrong result selects the other admissible label. The evaluation ends at a simulated choice or request for confirmation.

## Comparison fixed before ASR outputs

- **Single model.** Report Whisper-small and Whisper-base separately. Each delivers any admissible label that its parser produces. Whisper-small is the primary comparison, selected by checkpoint size before observing outcomes.
- **Agreement.** Deliver the label if both checkpoints produce the same non-null label. Request confirmation if their labels differ or either is null.
- **Always confirm.** Confirm every request.
- **Confidence at matched coverage.** Among rows with a Whisper-small label, retain exactly as many as agreement, ranking by decreasing Whisper-small average log probability. Break ties by ascending SHA-256 of a stable recording identifier when supplied, otherwise of the frozen export row index. Eligible predictions lacking confidence come last. This comparison uses the cohort's observed coverage to set the count. It evaluates ranking; it does not estimate a prospective operating threshold.
- **Uniform selection at matched coverage.** Select that same number uniformly without replacement from all Whisper-small non-null decisions. Compute the expected counts and exact hypergeometric wrong-count distribution, conditional on this cohort and eligibility set. Report the probability of at most the agreement policy's wrong count as a reference for uniform selection on this finite cohort. This is not a population significance test.

The main matched-coverage comparison is pooled. A secondary comparison matches each voice setting's coverage separately, preserving the mix of delivered requests. Both random references keep the same candidate pool as their confidence comparator.

## Reporting

For each deterministic policy, record correct deliveries, wrong deliveries and confirmations over all planned requests. Also report coverage and wrong fraction among delivered requests, which is undefined at zero coverage. Count agreement dispositions for both-null, only-base, only-small, non-null disagreement and non-null agreement. In paired comparisons, report both, either and neither for correct delivery, wrong delivery and any delivery. Keep differences by frame family and by voice.

For each pair and voice, report whether both members were delivered correctly, both produced the same delivered label, or either was confirmed. When both members select the same label, exactly one was sent to the wrong branch by construction. Keep pair-voice repetitions nested under the pair ID for counts of pairs with both members correct under both voices. Record uncertainty descriptively for these finite scripts, voice settings and checkpoints. The random reference quantifies a fully specified selection mechanism on those fixed outcomes.

## Missing-record control

Replay each existing transcript with a second menu that lacks the requested record. Preserve the original non-reference choice and replace the reference menu position with the lexicographic successor of its canonical label among same-category labels present in other pairs, excluding both original labels. Wrap to the first candidate if needed. Choose once per pair and reference label and retain that choice across voices and models. Provide the same complete category alias mapping to the parser. The original gold label defines the simulated catalog state and is absent from the menu the parser sees. Abstention is correct in this state.

Construct the new menus from the paired manifest before reading ASR outputs. As a functional control, feed the original script to the parser with each reduced menu, and require abstention. Report false selections and appropriate confirmations for base, small and agreement, distinguishing the retained choice from the newly introduced choice. Use the same recordings and keep this control outside the main denominator. This exercise estimates errors for the frozen lookup catalogs, with overlap across both conditions and repeated voice settings.
