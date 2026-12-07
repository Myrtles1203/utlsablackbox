> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/public_benchmark/runner/README.md`；源文件SHA-256：`308c9428d492abf39ecdbaeea5d6774070aec9c55e479bcc303db15a005d865b`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Public-development runner

This directory is the new A18 runner. It imports the frozen A10 `SharedProxy`,
`Objectives.loss`, token/metric helpers and model paths, and calls the exact A15
update function for UTLSA. It never changes a historical module's `HERE` or old
artifacts. The sibling adapter supplies the registered RGE/DGWE strategies.

All commands below run from this directory with the existing Python environment.
`prepare`, `verify`, `recover`, and the CPU validator do not initialize CUDA.
Each stage directory is new and cannot overwrite a previous preparation.

```bash
python -B validate_cpu.py
python -B runner.py prepare --stage-dir stages/dev-v1
python -B runner.py verify --stage-dir stages/dev-v1
```

Preparation reads `../data/manifest.json` and `../protocol.md` by default. It
copies and hashes the six complete source/target WAVs, prepares the exact target
tokens/EOS, and saves seed-0 method-native initial states on CPU. UTLSA's raw
delta is exactly one CPU `uniform_(-.025,.025)` draw from seed 0. RGE/DGWE start
at their documented zero delta. The stage seal binds all runner/adapter code and
documentation, the current passing CPU validation report, analysis code, root
protocol, original/copy input bytes, initial states, and the runtime environment.
Weights reuse A15's previous full SHA256 cache after checking its A16 provenance
and the historical size/mtime; subsequent verification also checks inode,
ctime, device, exact model file set, and current SHA256 for all small files.

The root creates a separate release file after independent review. The runner
has no `release` command. A minimal shape is below; paths are absolute and SHA
values must be the actual reviewed files. The review JSON must contain
`"approved": true`. A smoke-only release should include only the smoke grant;
formal grants are issued after the smoke is reviewed.

```json
{
  "schema": 1,
  "owner": "root",
  "approved": true,
  "input_seal_sha256": "STAGE_INPUT_SEAL_SHA256",
  "independent_review": {
    "path": "/absolute/path/independent_review.json",
    "sha256": "REVIEW_JSON_SHA256"
  },
  "allowed_modes": {
    "smoke": {"device": "cuda:3", "hard_limit_seconds": 720.0},
    "generate:block0": {"device": "cuda:3", "hard_limit_seconds": 3240.0},
    "generate:block1": {"device": "cuda:3", "hard_limit_seconds": 3240.0},
    "score": {"device": "cuda:3", "hard_limit_seconds": 720.0}
  }
}
```

Released commands are:

```bash
python -B runner.py smoke --stage-dir stages/dev-v1 --release /absolute/smoke_release.json
python -B runner.py generate --stage-dir stages/dev-v1 --block block0 --release /absolute/formal_release.json
python -B runner.py generate --stage-dir stages/dev-v1 --block block1 --release /absolute/formal_release.json
python -B runner.py recover --stage-dir stages/dev-v1
python -B runner.py score --stage-dir stages/dev-v1 --release /absolute/score_release.json
python -B runner.py recover --stage-dir stages/dev-v1
```

The two generation blocks run sequentially on GPU3 in the current release.
The guard also supports independent concurrent blocks on different registered
devices if a future stage explicitly freezes that allocation. An independent Python guard
starts each GPU worker in its own process group and kills the group at its
registered external time limit. Its clock starts before verification/imports;
loading, failed attempts and all saving are included. Each job has its exact
argv, stdout/stderr, hardware snapshots, closed external time, and internal cost
evidence. Costs take the maximum internal/external seconds per job and sum
independent jobs/devices. A resumed job shares the remaining released mode cap.
The device must already be an unused RTX 3090 at 300 W; the runner does not change
power or terminate another process. All three methods of a pair share a device.
Method order cycles UTLSA/RGE/DGWE, RGE/DGWE/UTLSA, DGWE/UTLSA/RGE and repeats.

Each trajectory's 300 s starts before loading its input, restoring initialization,
constructing objectives and encoding the target. Full FP32 optimizer/adapter
state, global and adapter RNG, progress, raw FLOAT WAV and hashes are committed
on a common 5-second wall-clock cadence. The first complete update is saved,
updates within the reserve window of the next cutoff are saved, and the last
unsaved complete update is saved at normal stopping if the remaining save
reserve fits. Smoke saves both updates. Other updates write lightweight progress. The state and waveform are fsynced, a directory
commit is published, then a durable primary receipt is written. Only then is the
completion time sampled and recorded. The timing acknowledgment and progress I/O
also remain inside the trajectory clock. This avoids counting a long update or
slow save in an earlier endpoint. The last fully committed completed-update
candidate at or before 100/200/300 s is selected; no initial-only candidate is a
success. Saving/selection use no extra objective or ASR calls. Runtime reports
checkpoint bytes and total I/O time. CPU validation measures this policy on a
14 s waveform; actual GPU copy/synchronization time is charged at runtime.

The CPU 14-second waveform measurement found about 0.23–0.35 s per full save
(3.6 MB UTLSA / 7.2 MB RGE or DGWE), so the registered five-second cadence
avoids imposing this I/O on every fast UTLSA update. The full-save measurements
remain in versioned CPU reports; runtime totals are separately measured.

One reserve rule applies to all methods:
`max(5s, 2*max(last5_full_update_and_save_seconds, bootstrap=30s)+1s,
2*max(last5_save_seconds)+1s)`. It gates each update; objective calls and
backward hooks also check that at least 5 s remain. A CUDA call can outlast an
estimate, so only already committed candidates qualify, and the independent
guard closes the process. RGE/DGWE account for all actual smoothing calls
(normally 15 forwards/backwards per update); every started proxy call is durably
logged, including partial failed steps. No actual step count is inferred from a
nominal budget. Early endpoints already closed before a later numerical failure
retain their committed candidates. Failure before an endpoint makes it a known
failure; interrupted unresolved endpoints are infrastructure unknown.

CPU `recover` requires every external job clock to be closed. If one parallel
block is still open, a completed block defers recovery. It preserves torn final
ledger bytes, partial directories, failures, and every prior score row. A blind
generation resume uses the same last committed full state/RNG, the same method
and initial seed, and the cumulative external trajectory time including lost
work. Algorithm/numerical failures never get a retry. Missing output after an
external interruption remains unknown until blind completion or final closure:

```bash
python -B runner.py recover --stage-dir stages/dev-v1 --seal-unknown
```

`--seal-unknown` is a final, immutable closure; further generation is refused.
Normal recovery waits for all 18 registered trajectories before sealing formal
generation. All 54 endpoint slots and 48 clean source/target model controls are
retained: `(6*3*3 + 6*2)*4 = 264` score slots. No formal model decode is possible
before the generation seal. The separate smoke commits two updates for each
method on the first pair, seals all three candidates, then permits only the
three proxy model decodes of candidates and clean controls (15 planned reads).
Smoke never loads or decodes large-v3.

Scoring uses the unchanged A15 English/transcribe greedy configuration,
`max_new_tokens=128`, no timestamps. It saves raw generated token IDs, exact text,
normalized full word-sequence metrics, raw match, WER and reference-control
metrics. A query-start record is fsynced before each generate call, so interrupted
queries remain charged. Recovery fills every planned slot and never replaces a
completed decode; another released score job reads only missing slots. A complete
score of a failed/missing generation slot is never invented. `complete`, `failed`
and `infra_unknown` distinguish successful readout, known algorithm failure and
infrastructure missingness. Main 300 s eligibility stays explicit in the data.

`generation/endpoint_manifest.json` contains all 54 endpoints and chosen commit
metadata; `generation/score_slots.json` contains the 264 planned rows. Raw score
results are in `scoring/attempts/<job>/rows.jsonl`; complete canonical snapshots
are immutable `scoring/recovery-NNN.json` with `rows`, counts, actual query totals
and reconciled costs. Rows expose `pair`/`pair_id`, `method`, `endpoint_seconds`,
`model`, `kind`, `status`, `failure_category`, candidate hashes, steps, text,
token IDs, metrics and timing. Pass a final recovery snapshot to the sibling
analysis program; no research conclusion is generated by this runner.
