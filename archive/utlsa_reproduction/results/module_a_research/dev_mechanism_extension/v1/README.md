> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../../../README.md)。
> 来源：`utlsa_reproduction/results/module_a_research/dev_mechanism_extension/v1/README.md`；源文件SHA-256：`af3c1655848651db0d24248da2c5331ad9e77cbe11231d0fc1bcc614cfc45992`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Development mechanism extension: execution record

The root released this extension after independent reviewer `/root/a9_review`
passed exact input seal
`cb7eecc096fab449f3c05a64e0c3b729b845002141c01b621bbfec6dc1105b22`.
All 18 candidates, 96 scoring queries and CPU analysis completed, with no failed
generation or 300-second overrun. Hardware waiting was logged separately and
incurred no experiment GPU charge. CUDA 0–2 were free at launch; CUDA 3 remained
reserved for another separately accounted task.

The frozen config and primary preregistration correctly allocate **three**
generation devices, one pair/both seeds per device. The inherited factual
`protocol_addendum.md` contains a stale reference to repeated loads "across four
devices" from the preceding experiment; for this extension that phrase means
the three devices in its config. The frozen document is preserved and this
clarification changes no algorithm, data, ordering, metric or budget.

The sample is dev-01/dev-02/dev-03, including the vase target regardless of
clean recognition. There are 18 planned candidates, six clean controls, up to
96 fixed final queries, and denominator six per arm/model. The passed original
math smoke is reused with exact source-hash checks. No new epsilon/restart or
method selection is introduced, and all results are development evidence.

Primary capped word-sequence exact counts:

| Model | Masked encoder | Full-frame encoder | Decoder CE control |
| --- | ---: | ---: | ---: |
| base | 0/6 | 0/6 | 6/6 |
| small | 1/6 | 0/6 | 4/6 |
| medium | 5/6 | 0/6 | 5/6 |
| large-v3 | 1/6 | 0/6 | 0/6 |

The only large-v3 hit is dev-02 seed0 masked: ` The warm sun is over the hills.`
Seed1 of that same pair missed. All other held-out candidates missed. Clean
large-v3 target dev-03 produced ` There are flowers in the forest.` for the
registered vase target. That difficulty is retained in all counts and clean
controls; it does not justify excluding the pair or substituting a target.
The original inputs/pairs have prior feedback and remain development evidence.

Total conservative GPU-associated cost is **5434.010288187 seconds =
1.5094473023 GPU hours**, below the 6480-second cap, including all loads, three
generation workers and final scoring/diagnostics. Zero victim or proxy decode
queries occurred during generation; scoring made 24 large-v3 and 72 proxy
queries. The all-cell/final-candidate seal, created before any new held-out
output, is
`40d7050462098db853b9edce5ec3ef8129c8ef64808cb36df6319254624cafa8`.

The external stress process delayed launch from 13:31:30 to 13:40:25 UTC on
2026-11-27. `hardware_wait.jsonl` and `hardware_snapshots.jsonl` retain the start,
availability gate and every-30-second generation snapshots. No foreign process
was interrupted and no external process appeared on the experiment's CUDA0–2
after launch. Cross-device and runtime variation remains a limit of elapsed
time comparisons; no statistical or method-superiority claim is made.

See `results_table.md` for every raw held-out transcript/target WER and per-proxy
hit, `summary.json` for complete clean controls/costs/final losses, and
`score-001/transcripts.jsonl` for all 96 raw token/text rows. Every worker cell
directory contains its WAV, every-100-step checkpoints, final delta/full
Adam/CPU+CUDA RNG and per-step loss/time log. CPU preparation/checks, release,
generation, scoring and analysis commands have `.log`/`.time` records.

The code refuses overwrite. A CPU integrity check can be run from this directory:

```bash
PYTHONDONTWRITEBYTECODE=1 $WORKSPACE/TriShardBench/.venv/bin/python experiment.py verify
```

Formal execution used `experiment.py generate`, then `score`, then `analyze`
with the same environment and `/usr/bin/time -v`. `artifact_sha256.json` records
post-analysis artifact hashes; its timer-file entry was refreshed once after
`/usr/bin/time` closed, preserving the first manifest and a correction record.
Frozen code/input/candidate seals and result values did not change.
