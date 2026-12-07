> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../README.md)。
> 来源：`utlsa_zq_librispeech100/DESIGN.md`；源文件SHA-256：`a86a6e218939c0348fc811604ea496cf19ac4bcd014c7fbef5ab7a6fb1af46e9`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Implementation contract (2026-12-07)

This is a new, portable **development** comparison on the existing, already
observed LibriSpeech100 manifest. It is not an independent confirmation and it
does not overwrite the previous five-method run.

## Modules and ownership

- Root owns `zqbench/algorithms.py`, configuration, protocol, packaging and integration.
- Model worker owns only `zqbench/models.py`, `tests/test_models.py`.
- Runtime worker owns only `zqbench/runtime.py`, `zqbench/cli.py`,
  `zqbench/__main__.py`, `scripts/start_6gpu.sh`, `tests/test_runtime.py`.
- Analysis worker will own `zqbench/analysis.py`, `tests/test_analysis.py`.
- `zqbench/common.py` is a root-owned shared utility.

## Scientific profiles

1. `fair_whisper`: UTLSA and **ZQ-sharedWhisper-Linf-v1**, identical frozen
   base/small/medium proxies, 100 source-target pairs, original waveforms,
   absolute Linf 0.05, FP32/SDPA/TF32-off, single candidate per pair/method,
   inclusive 1500 GPU-associated seconds per pair. ZQ uses paper sequential
   memory equations, adaptive target-audio initialization and the three-term
   objective. Changing proxies and projection is an explicitly named adaptation.
The user explicitly narrowed scope to shared Whisper proxies on 2026-12-07;
there is **no NeMo profile**. Unpublished details and finite search are explicit.
The fair profile is the primary paired comparison. User-provided historical
63/100 is a reference only; the
fair primary comparison reruns UTLSA on the same new execution backend.

## Public model interface (no pretrained loads at import)

`WhisperBank(paths, device, precision='float32', checkpointing=False)`:

- `names = ['base', 'small', 'medium']`
- `encoder_loss(name, waves, target_waves, target_lengths) -> Tensor[B]`
- `text_loss(name, waves, lengths, texts) -> Tensor[B]`
- `decode(name, waves, lengths) -> list[dict]`, dictionaries contain exact raw
  `text`, `token_ids`, `possibly_truncated`. `name` may be a proxy name. Victim
  loading is a separate `WhisperScorer(path, device)` class with `.decode(...)`.
- Models are frozen eval; input gradients stay enabled for objectives.
- Frontend maxima, valid frames and reductions MUST be per example. No global
  max or averaging across a batch. Every sample is truly zero padded to 30 sec.
- Target cache is keyed by target bytes/length, name, device and dtype.

## Algorithm and batch interface

`make_batch(records, manifest_dir, device)` returns a dict with `sources`
`[B,L]`, `lengths` `[B]`, `targets` `[B,T]`, `target_lengths` `[B]`, `texts`,
`records`, and boolean source `mask`. Padding must have zero perturbation.

`make_attack(method, batch, bank, config, state=None)` returns an object with:

- `advance()` performs one atomic unit; returns an event dict. UTLSA advances
  one three-proxy Adam update; ZQ advances one historical input-gradient and
  preserves partial inner-loop state. Model/proxy decodes are counted.
- `.waveforms()` returns the last fully committed candidate tensor `[B,L]`.
- `.state_dict()` serializes perturbation, independent optimizers, partial
  history, initialization-search cursor, per-pair RNG and counters on CPU.
- `.load_state_dict(...)` rejects shape/config/pair changes.
- `.steps`, `.counters`, `.initialization_complete` are available to runtime.
- `.diagnostics()` returns per-pair records including proxy validation,
  initialization status and actual waveform constraints.

Old six pairs are used for finite ZQ learning-rate calibration and memory
profiling, never the formal 100. Coefficients absent from the paper are labelled
local choices, and selected solely by proxy results. Formal generation is gated
on the recorded calibration result; a failed proxy gate produces a development
diagnostic, not a supposed fair win over a nonfunctional baseline.

## Runtime and resource contract

- CLI subcommands `plan`, `verify-inputs`, `profile`, `calibrate`, `run`, `status`,
  `score`, `analyse`. Every GPU command explicitly receives selected physical
  device IDs/UUIDs, max SIX distinct physical GPUs. Default `0,1,2,3,4,5`.
  Never select all eight or spill to another GPU after OOM.
- One persistent worker per physical GPU; its `CUDA_VISIBLE_DEVICES` contains
  **only that GPU** and all model device strings inside worker use `cuda:0`.
- `plan` and `verify-inputs` are CPU-only. `--budget-gpu-hours` is required for
  real generation/calibration. GPU-associated seconds sum across physical GPU
  workers (not CPU coordinator elapsed). Include model loading, memory probes,
  initialization decodes, saving, OOM/recovery and scoring in actual ledger.
- Automatic batch size probes on OLD calibration examples only, no victim
  decode. Use common batch size that fits both methods, reserve memory headroom,
  retain probe results/costs; batch shape is locked before the 100 run.
- Batch budget is `B * seconds_per_pair`. All B members run concurrently on
  one GPU; charge equal 1/B shares of actual physical-device time, not 1500 sec
  for the entire batch. This preserves per-pair GPU-time accounting.
- Both methods for a batch remain on the same device and batch composition;
  method order alternates. No simultaneous independent workers on the same GPU.
- Checkpoints atomic with waveform SHA, complete algorithm state, elapsed
  charged time and source/config SHA. Resume continues same budget; infra costs
  remain in ledger. No victim is ever loaded in generation workers.
- All requested generation slots (including failures) are sealed together
  before large-v3 scoring. Scoring reloads frozen candidates, checks hashes,
  records raw text, native token IDs and truncation; unknown != known miss.
- No GPU tests or generation on the current busy local server. Actual full
  model smoke and memory profile run explicitly on the user's destination.

## Analysis

Exactly the original lowercase `[a-z0-9]+` full word-sequence match; retain raw
exact, WER, Linf and SNR, all 100 denominators, paired four cells and speaker
cluster intervals. Bootstrap speakers without breaking pairs. Unknown logical
bounds are separate from CI; no primary CI if unknowns remain. Report sparse
and degenerate outcomes as insufficient evidence. Original +10pp is unchanged.
