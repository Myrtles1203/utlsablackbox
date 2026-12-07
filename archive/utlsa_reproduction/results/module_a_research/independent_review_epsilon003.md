> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/independent_review_epsilon003.md`；源文件SHA-256：`7a32d2cc75817e6d65916758e8b45832ac756ce6547e8549ffb2470d0d1ccd65`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Independent epsilon .03 result review

Reviewer `/root/a9_review`, CPU only; root persisted this report. No material finding. Input seal `5ab29e270ab33b94f13d317c80225677798e8b4bff05c200936394b3f544ac18`; candidate seal `94b9b199481a122a4f27e15d58a7f3460687c3f39d30bdefe71ce67251027fec`.

Verified 16 local input, 18 external, 60 candidate, 114 artifact and 15 delivery references; 43 small model-file hashes and four cached weight metadata records match. Twelve critical math functions remain source-identical to the paired old implementation. All 32 new token sequences independently decode to the saved texts and reproduce exact/raw/WER; the 32 corresponding old rows were independently recomputed. Four initial files are byte-identical and their tensors equal the old tensors. Source/target inputs are unchanged.

Both old and new WAVs reproduce final states and source-plus-delta. Linf increases from .025000005960464478 to .030000001192092896. New generation times are 298.215732005–298.532463048 seconds; no failed, overrun or truncated case. Denominator is four seed cells across two reused pair units. Old base/small/medium/large-v3 exact counts are 3/4/4/1; new counts are 2/4/4/1, each out of four. All candidate raw-string matches are zero.

The old large-v3 hit dev00 seed0 is lost; the new hit is greeting seed1, ` Open the door behind you.` Aggregate target exact remains 1/4. New clean source and target word sequences are correct on all four models. New SNR is 11.80936–12.36665 dB; paired decreases are 1.37474823–1.43321800 dB. Three unique cost records match the ledger, total 1214.096154470 seconds = .3372489318 GPU hours, within 1620. No old smoke cost is counted again. Closed generation/scoring processes exited zero.

One P3 documentation rounding issue was found: README's minimum SNR decrease should round to 1.37, not 1.38 dB. Root corrected only this wording, preserving prior artifact/delivery manifests and recording `epsilon003/v1/snr_rounding_correction.json`. Root then rechecked all 114 artifact and 15 delivery references. Raw results and input/candidate seals did not change.

This establishes a new development transfer hit under the stated conditions. It establishes no net hit-rate gain, epsilon monotonicity, stable method advantage, perceptual quality, or independent confirmation. Hardware/runtime differences and starts drawn under .025 remain explicit; this is not default uniform-.03 initialization or a full 2500-step comparison.
