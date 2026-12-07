> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/independent_review_a11.md`；源文件SHA-256：`4fa54a48af849c4aaa4d8a9e2fa4f4451084b751bcffb3047e631d6a35149bd7`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Independent A11 result and sigma-zero preflight review

Reviewer: `/root/a9_review`, CPU-only, 2026-11-27. Root transcribed the review because the reviewer role is read-only. No CUDA, pretrained-model forwards or GPU reruns. No unresolved material finding.

## Extension and pooled development results

Input seal `cb7eecc096fab449f3c05a64e0c3b729b845002141c01b621bbfec6dc1105b22`; candidate seal `40d7050462098db853b9edce5ec3ef8129c8ef64808cb36df6319254624cafa8`. Verified 20 local and 11 external input references, 191 candidate references, and 245 corrected artifact references. Independent tokenizer decoding reproduces all 96 saved texts; independent lowercase `[a-z0-9]+` exact, raw exact, edit distance and WER reproduce all target/reference metrics. There are 72 candidate and 24 clean rows, comprising 24 held-out and 72 proxy queries. All 18 planned candidates are complete and eligible, with no failure, overrun or truncation. Each arm/model denominator is six seed cells across three pair units.

Counts in masked/full/CE order: base 0/0/6; small 1/0/4; medium 5/0/5; large-v3 1/0/0. Sole held-out normalized hit: dev-02 seed 0 masked, ` The warm sun is over the hills.` Raw exact is zero for every held-out arm. All 18 FLOAT WAVs equal saved final-state source plus delta after declared clipping; hashes match. Linf is .025000005960464478, within .025+1e-7. Generation endpoints are 298.216294330–298.872956952 seconds. Six pair-seed initial tensors match their hashes and are shared across all three arms. Generation made zero victim/proxy decode queries. The dev-03 clean-target vase/forest mismatch remains included.

Four unique cost records match their ledgers: block 0, 1792.894846466 seconds; block 1, 1792.532706288; block 2, 1792.518106937; scoring, 56.064628496. Total 5434.010288187 seconds = 1.5094473023 GPU hours. The prior-cost list is empty; old smoke is not charged twice. Root separately uses the more conservative 1.56 GPU-hour charge, including closed process overhead.

The combined A10+A11 report matches all 120 raw candidate scores and six source-hash references: 30 candidates, ten cells per arm, five pair units. Counts in masked/full/CE order are base 3/1/10, small 5/2/8, medium 9/2/9, held-out 2/0/0. Both held-out hits are masked seed 0 (dev-00 and dev-02); both seed-1 counterparts miss. Combined measured cost is 9073.670477304 seconds = 2.5204640215 GPU hours. These are sequential development panels; the extension followed inspection of A10. They support no independent confirmation, IID population claim, or ten-independent-pair denominator.

Resolved P3 provenance issue: artifact manifest retained stale README SHA `ea298c1134474b2fdcf99617061cab51df40fd751d8a81ed16c56e6308617d01`. Worker preserved `artifact_sha256_before_readme_correction.json`, documented `artifact_readme_correction.json`, and changed only that entry to `af3c1655848651db0d24248da2c5331ad9e77cbe11231d0fc1bcc614cfc45992`. All 245 entries then pass. Input/candidate seals remain unchanged. Parent-level `dev_mechanism_extension/delivery_manifest.json` also verifies all ten references, including the corrected manifest and combined reports.

## Sigma-zero diagnostic preflight

PASS exact input seal `0173cdee290fd206d43274290ac2e1739b1e6665248c61c5014f89bdf8342e2a`. Verified ten local and ten external hashes, and 41 model metadata identities. The sole deep configuration change is sigma .001 to zero; parent generator is unchanged. Saved greeting/dev00 seed-0 initials are bitwise equal to their original sigma=.001 tensors, hashes `d316cd6c7eb6424da63880910fce6bcb7182ddb3fedfca5761e1a3825e39de4e` and `faedc251cbf5de19d943a6bb81ee454fd7e8e60df304c84bc0b229f1a6ca8082`.

The worker only routes new output paths and checks actual initializer identity. Two CPU tests pass. The actual controller function with in-memory process/filesystem stubs confirms sequential launch/wait of both jobs before the candidate seal, retained missing states, primary failure for missingness, and six inputs by five models = 30 score slots. Scoring checks the state/WAV seal before model loading. Aggregate cap is 792 seconds on GPU 1; watchdog reserves five seconds for finalization, child ceilings are 340 seconds, and scoring has reserved time. Root release, device availability and canonical A14 versus sealed A12 alias are launch records.

This is a two-pair, seed-0, same-wall-budget diagnostic of a local adaptation, not author-method replication or independent confirmation. No further tuning is authorized by this review.

Validation used standard-library JSON/hash checks, local tokenizer decoding, CPU checkpoint/WAV comparisons, two unittest fixtures and an AST-compiled controller mock. Root release was subsequently sent for the reviewed seal; runtime results are separate.
