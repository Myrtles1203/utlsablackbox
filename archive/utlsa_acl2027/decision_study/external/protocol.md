> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/decision_study/external/protocol.md`；源文件SHA-256：`f8ea16f36cb502b5214aa8331a53133f885f7aeb6282e3c4c1feaf9866edb804`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# External validation on archived human speech

## Question

Does normalized full-transcript equality agree with the lexical retention of a single explicit percentage in ordinary recorded English speech? Evaluate the same CSV rows with the authors' stored Whisper large-v2 and large-v3 hypotheses. These observations trace recognition of a value in the transcript. They do not test an assistant action or estimate how often a listener would understand the number.

## Frozen source and cohort rule

Use the complete CSV released by the HALAS authors, including both documented splits. Import as a properly quoted CSV, preserving embedded newlines and checking field count and recording ID uniqueness. No hypothesis, score, hallucination label, or model agreement enters selection. Include rows whose nonempty human-corrected reference contains exactly one explicit percentage drawn from the scalar digit or English number-word grammar in the scorer, with a percent sign or percent unit. Exclude marked inaudible or ambiguous spans, percentage-point expressions, fragments with no recognized number, and contexts containing adjacent ranges, alternatives, comparator, or approximation phrases. Preserve the sign and unit. Report missing reference text and each exclusion reason. Do not replace a missing corrected reference with the original reference.

The source uses real Earnings22 speech and intentionally favors disagreement among recognizers. Keep source call identity as the cluster. Corpus rows are not independent speakers. If byte transfer is unavailable, recover complete physical lines from the public raw CSV presentation with overlaps. Record the recovery method, line coverage and the checksum of the recovered representation. Never count truncated records or silently replace them with parsed guesses. If complete recovery fails, use only complete verified records, report exact coverage, and use the findings descriptively.

## Fixed comparisons

- Full-transcript match uses Whisper English normalization symmetrically on the corrected reference and the archived output. Simple ASCII word-token match is a secondary baseline. Keep their per-row 2x2 tables against percentage retention.
- A correct percentage prediction contains one unambiguous recognized scalar in a percentage expression and agrees with the signed decimal value from the reference. A different unambiguous scalar is a wrong resolved value. Missing, ambiguous, out-of-grammar or multiple percentage expressions receive an unresolved outcome. A blank stored model prediction is reported separately and contributes to the unresolved denominator. Comparator and approximation phrases in the hypothesis do not establish an unconditional scalar.
- Report row counts and paired joint outcomes for large-v2 and large-v3. A detected percentage can retain the value while misstating its bearer, time span, direction of change, or reference category. Do not turn this lexical proxy into claim-level semantics.
- Use the call block for any uncertainty assessment. With a small or concentrated set of source calls, report descriptive counts and call-level coverage. Analyze both archived checkpoints irrespective of the direction of the difference.

The corpus schema and normalization behavior were inspected before freezing this design, without computing cohort metrics. The model checkpoint and decoder settings refer to the HALAS authors' inference documentation.

[Archive and data card](https://github.com/DSP-AGH/HALAS) · [Published CSV](https://raw.githubusercontent.com/DSP-AGH/HALAS/main/HALAS_dataset.csv) · [Inference metadata](https://github.com/DSP-AGH/HALAS/blob/main/inference_parameters.md) · [HALAS paper](https://arxiv.org/abs/2606.23048)
