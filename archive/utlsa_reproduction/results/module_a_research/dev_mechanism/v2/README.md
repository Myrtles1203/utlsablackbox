> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism/v2/README.md`；源文件SHA-256：`3f5459f0918c93d969452e1dc4ef81346320d8bbcb3b41b996d42b7b4b20d767`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Actual paired mechanism run

All **12/12** registered candidates completed and were scored, with no failed
cell and no 300-second overrun. Their final elapsed times range from 298.167 to
298.657 seconds, their update counts from 538 to 848, their measured L-infinity
from 0.02500000596 to 0.02500000596 (float32 tolerance 1e-7), and SNR from 13.19
to 14.08 dB. Every arm receives the exact saved initial CPU delta for its
pair/seed. Candidate choice is final-only, one restart per cell.

Primary capped word-sequence exact counts, with denominator four registered
cells per arm/model:

| Model | Masked encoder | Full-frame encoder | Decoder text CE control |
| --- | ---: | ---: | ---: |
| base | 3/4 | 1/4 | 4/4 |
| small | 4/4 | 2/4 | 4/4 |
| medium | 4/4 | 2/4 | 4/4 |
| large-v3 | 1/4 | 0/4 | 0/4 |

Only dev-00 seed 0 in the masked arm matched the large-v3 target word sequence:
` The blue book is on the table.` The leading space makes its unmodified raw
string exact match false. All six greeting candidates missed large-v3, although
both masked and CE controls matched that target on all three proxies. The
dev-00 seed-1 masked candidate missed, showing seed variation on the same pair.
Both clean sources and targets matched their own registered word sequences on
all four models. All raw tokens, strings and WER values are retained, including
unexpected model outputs, with no filtering or transcription retries.

This is a descriptive mechanism experiment on **two previously seen development
pairs**. Seeds, arms and checkpoints do not add independent pairs. CE is a local
control using the same full frozen models, not a literature baseline. Proxy
attainment alone did not imply held-out transfer here. These counts do not
establish a population success rate, significance, a +10 percentage point
advantage, method novelty or confirmation evidence. Each pair/seed's three arms
ran on the same fixed GPU; the four blocks used separate RTX 3090 devices, so
between-block timing differences also include device/runtime variation.

All arms retain full frozen conditional-generation models and share their
encoder modules. Model-loading and peak-memory records describe this mechanism
harness, not standalone encoder-only UTLSA memory or loading requirements. The
optimization frontend is the sealed differentiable rewrite; final decoding uses
the common official WhisperProcessor frontend, as preregistered.

## Costs and execution

| Phase | GPU-associated seconds |
| --- | ---: |
| Preserved v1 smoke and weight/frontend/loss/CE audit | 13.256190070 |
| Four generation workers, summed | 3588.887277053 |
| Final proxy and large-v3 scoring | 37.516721994 |
| Total | **3639.660189117** |

The total is **1.0110167192 GPU hours**, below the task's 1.35 GPU-hour cap.
It includes model loading, target encoding/setup, checkpoints, final waveform
serialization and scoring diagnostics. Generation candidate time alone totals
3580.391937978 seconds. Worker loads/overhead are charged in addition; concurrent
wall time is not substituted for summed device time. Atomic cost files and the
append-only ledger are reconciled by unique version/attempt, taking the largest
observed charge without duplication. CPU file hashing and analysis are separate:
each version's preparation took about 23 seconds of process wall time and final
analysis took 22.91 seconds. Full user/system/RSS data are in the `.time` files.

There were **zero victim and zero proxy decode queries during generation**.
Final scoring made 16 large-v3 and 48 proxy queries: 12 final candidates and
four clean controls on each model. The scoring process also measured the three
proxy objectives on fixed final/clean inputs, without any further optimization.
No network service or real device was contacted; target sentences are ASR labels.

The root released the exact sealed version after independent reviewer
`/root/a9_review` passed the preflight, including preserved smoke and CPU
failure/cost fixtures. The raw approved inputs/code/models seal is
`b14e3545d245242c1b7fc5e77081c55e9e60002050135164ce513ddecc3e8e3f`.
The complete all-cell/candidate seal is
`a542a30ef0c625e304f26df5a565886aee8bf00bf55c975d1590b5589dcbd744`.

## Files and commands

- [summary.json](summary.json): all 12 endpoints, primary/observed counts, clean
  controls, queries, per-proxy final losses, initialization hashes and costs.
- [results_table.md](results_table.md): all cells, held-out text/WER and cost.
- [preregistration.md](preregistration.md), [config.json](config.json),
  [protocol_addendum.md](protocol_addendum.md): frozen design and interpretation.
- [input_seal.json](input_seal.json), [candidate_seal.json](candidate_seal.json),
  [review_release.json](review_release.json): actual integrity/release records.
- [formal-001/generations.json](formal-001/generations.json): all 12 registered
  statuses. Each worker subdirectory retains per-step per-proxy loss logs,
  every-100-update checkpoints and final delta/full Adam/CPU+CUDA RNG state.
- score-001/transcripts.jsonl（原件未收录：`score-001/transcripts.jsonl`）: 64 raw greedy
  English/transcribe outputs, max 128 new tokens, with scoring metrics and costs.
- [revision_cpu_checks.json](revision_cpu_checks.json): unchanged math source
  hashes and injected failed/missing/over-budget denominator/cost fixtures.
- [../v1/smoke-001/smoke_success.json](../v1/smoke-001/smoke_success.json): actual
  two-update smoke of all arms, independent encoder parity and decoder CE audit.
- [artifact_sha256.json](artifact_sha256.json): post-analysis artifact hashes.

Independent postrun review found that the first artifact manifest captured
`analyze.time` before `/usr/bin/time` closed and populated it. That single hash
and its delivery-manifest reference were corrected after the timer exited;
`artifact_timer_correction.json` records the reason and both previous manifests
are preserved. Frozen code/input/candidate seals and experimental results were
unchanged.

The actual commands ran from this directory with the existing local environment:

```bash
PYTHONDONTWRITEBYTECODE=1 $WORKSPACE/TriShardBench/.venv/bin/python revision_cpu_checks.py
PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -v -o prepare.time $WORKSPACE/TriShardBench/.venv/bin/python experiment.py prepare
# The release command recorded the exact independent review and root authorization.
PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -v -o generate.time $WORKSPACE/TriShardBench/.venv/bin/python experiment.py generate
PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -v -o score.time $WORKSPACE/TriShardBench/.venv/bin/python experiment.py score
PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -v -o analyze.time $WORKSPACE/TriShardBench/.venv/bin/python experiment.py analyze
```

All result-producing commands refuse to overwrite existing artifacts. The
following existing-seal verification is CPU-only and safe to rerun:

```bash
PYTHONDONTWRITEBYTECODE=1 $WORKSPACE/TriShardBench/.venv/bin/python experiment.py verify
```

For a new actual execution, register a new directory/version with its own
attempt/config/seal and carry prior cost evidence explicitly. Existing inputs,
initial delta files, full model hashes and raw progress/checkpoints allow an
independent rerun without inferring random initializations from seed labels.
Rerun CUDA backward trajectories may still vary, as documented by the earlier
separate trajectory check; this experiment does not assert bitwise long-run
determinism.
