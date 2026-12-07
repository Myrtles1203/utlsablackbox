> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/epsilon003/v1/README.md`；源文件SHA-256：`88ec5cde756a37b0b93507535f845bfe12f6294754ced4e93768cef64b44e062`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Paired epsilon 0.03 check

This frozen experiment changes the projection limit from 0.025 to 0.03 for
the four existing masked greeting/dev-00 seed0/seed1 cells. It copies their
exact original saved initial perturbations, without rescaling. Those starts
remain uniform at the original 0.025 bound; this isolates the projection limit
and is not the algorithm's default fresh uniform-0.03 initialization.

All four candidates, 32 scores and paired CPU analysis are complete, with zero
failed cells and zero 300-second overrun. Input seal:
`5ab29e270ab33b94f13d317c80225677798e8b4bff05c200936394b3f544ac18`.
`prepared_copy_identity.json` checks that all four prepared initial files are
byte-identical to their old counterparts. The critical loss/frontend/optimizer
functions are source-identical to the passed original smoke. Root release of
this exact seal and explicit completion of the preceding ZQ job gated execution
on CUDA3 at 2026-11-27 14:02:46 UTC.

Two workers run sequentially on CUDA3, one pair/both seeds per worker. The
inherited full-model factual addendum references preceding experiment versions
and their four-device loading; this run has one physical GPU and two sequential
loads, as stated in the primary preregistration/config. This clarification
changes no sealed code, inputs, metrics or budget.

Preparation computed the full SHA256 of every model weight file. Later checks
of `.safetensors` compare its recorded size and modification time, so they are
metadata checks rather than repeated content hashes. Small model configuration,
tokenizer, code and input files continue to be checked by SHA256. This caching
choice follows the root's instruction to avoid repeatedly reading large frozen
weight files during the short paired experiment.

The hard cap is 1620 GPU-associated seconds (0.45 hours), with four 300-second
generation limits and up to 32 final decodes, including clean controls. All
four statuses/candidates are sealed before scoring. Results will report actual
perturbation/SNR and paired transcripts, without interpreting a larger allowed
perturbation as a method advantage or asserting imperceptibility.

## Paired results

| Pair | Seed | .025 large-v3 hit | .03 large-v3 hit | .03 steps | .03 seconds | .025 SNR dB | .03 SNR dB | Raw .03 large-v3 output |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| greeting | 0 | 0 | 0 | 812 | 298.440 | 13.80 | 12.37 | ` Hello, how are you?` |
| greeting | 1 | 0 | 1 | 809 | 298.532 | 13.74 | 12.37 | ` Open the door behind you.` |
| dev-00 | 0 | 1 | 0 | 816 | 298.216 | 13.22 | 11.85 | ` The blue bucket is on the table.` |
| dev-00 | 1 | 0 | 0 | 816 | 298.467 | 13.19 | 11.81 | ` The blue bucket is on the table.` |

Total large-v3 word-sequence exact remains **1/4 at both epsilon values**, with
a gained greeting seed1 hit and a lost dev-00 seed0 hit. Raw-string exact is
zero because the successful output retains a leading space. New proxy counts
are base2/4, small4/4, medium4/4, versus old3/4,4/4,4/4. Both clean source/target
controls match their registered word sequences on all four models. All outputs
remain in the raw archive without retries, stripping or selective inclusion.

Actual L-infinity increases from 0.02500000596 to 0.03000000119, within the
registered float32 tolerance. Paired SNR drops by 1.37–1.43 dB. This check does
not show an aggregate target-hit gain and does not establish perceptual
imperceptibility, a method advantage or general epsilon monotonicity. There are
two reused development pairs and two seeds, not four independent pairs. The
old run used matched pair/seed blocks on different fixed GPUs; the new run used
CUDA3 for all cells, so step/timing differences also include hardware/runtime
variation. GPU backward trajectories are not asserted bitwise deterministic.

All four candidates were sealed before any new scoring:
`94b9b199481a122a4f27e15d58a7f3460687c3f39d30bdefe71ce67251027fec`.
There were zero victim/proxy decode queries during generation. Final scoring
made eight large-v3 and 24 proxy queries after the seal. No real device or
assistant action was invoked; the door sentence is only an ASR target label.

Conservative GPU-associated cost is **1214.096154470 seconds =
0.3372489318 GPU hours**, below 0.45 hours, including both sequential model
loads, all generation/checkpoints and final scoring/diagnostics. CPU preparation,
integrity checks, analysis and paired comparison are separate in the `.time`
records. The original smoke cost remains charged to its original experiment
and root cumulative ledger, with no duplicate extension/epsilon charge.

`paired_comparison.md`/`.json` contain all four old/new endpoints, target WER,
every proxy score, exact initial identities, steps/time and L-infinity/SNR.
`summary.json`/`results_table.md` report the new four-cell run;
`score-001/transcripts.jsonl` retains all 32 raw token/text rows. Worker cell
directories contain FLOAT WAVs, every-100-step/final delta/full Adam/CPU+CUDA RNG
and loss/time logs. The controller waited for the first same-GPU worker before
launching the second, as independently verified by CPU mocks.

Execution used the existing local Python and bytecode-disabled environment with
`experiment.py generate`, then `score`, then `analyze`, then `compare.py`;
individual `.log`/`.time` files retain commands and resources. Commands refuse
to overwrite an existing attempt. `experiment.py verify` can check the existing
seal on CPU using the documented weight-file metadata cache.
