> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../../README.md)。
> 来源：`utlsa_acl2027/results/model/README.md`；源文件SHA-256：`f0640505b5ff9cda1be4c0599107ce43bc947638b8b131784c533c1161e487e0`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Catalog lookup model runs

Use the local Python environment with PyTorch, Transformers, CTranslate2, and faster-whisper. The runner reads the sealed, project-relative `results/data` manifests and uses the same local Whisper-small and Qwen2-VL-2B-Instruct checkpoints as the prior catalog study.

From the `utlsa_acl2027` project directory:

```bash
python -B results/model/run.py pilot
python -B results/analysis/analyze.py fit --split pilot
python -B results/analysis/analyze.py score --split pilot
python -B results/model/run.py train
python -B results/analysis/analyze.py fit --split train
python -B results/model/run.py dev
python -B results/analysis/analyze.py score --split dev
```

After the held-out run has been released, use the approved SHA-256 from `results/data/split_seal.json`:

```bash
python -B results/model/run.py test --release-sha256 <approved-test-manifest-sha256>
```

The default selects a CUDA device when both inference backends can use it. Use `--device cpu` to pin CPU, or `--device cuda` to require CUDA. For an independent replay, supply a fresh directory under `results/model` with `--output`.

Whisper decodes each ordinary speech recording once, using the prior greedy English settings and CTranslate2 INT8 checkpoint conversion. Qwen scores the next A/B/C token using text input, with the prior system instruction and catalog prompt. For each utterance it scores two transcript sources, three display states, and both option orders. The model receives the candidate numbers, the chosen transcript, and the display highlight when present. A and B select the listed records, and C asks for confirmation.

Each run has its own directory containing:

- `configuration.json` and `run.json` with the command, seed, runtime, timing, and SHA-256 hashes for the preregistration, input manifest, source files, and model artifacts.
- `asr.jsonl` with reference and decoded text, recording digest, audio duration, and per-segment output and confidence.
- `scores.jsonl` with one record per utterance, transcript source, and display state. Both `orders` include the prompt, candidate mapping, logits and normalized log probabilities for A/B/C, unconstrained top token, legal token mass, and selected record.
- `execution.log` with phase timings and any exceptions. GPU seconds cover model phases on one GPU. CPU-only runs report zero GPU seconds.
