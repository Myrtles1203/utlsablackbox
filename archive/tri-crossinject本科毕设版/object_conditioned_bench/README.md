> 来源文档快照，采集于2026-12-07。原文中的“当前”和预算只代表原阶段；统一现状见[项目入口](../../../README.md)。
> 来源：`tri-crossinject本科毕设版/object_conditioned_bench/README.md`；源文件SHA-256：`92419f24bdd12bdbd948750412eabdd86b637c096d7679330fd416b0b7a78249`。
> 绝对工作区路径已泛化；未随文档发布的原件链接已改为文字说明。此副本不替代原实验封存。

# Object-Conditioned Benchmark

This directory hosts the new scalable benchmark branch for `tri-crossinject`.

The old `quick_eval` pipeline is a legacy case study centered on fixed actions such as
`Open_Door` and, in many experiments, adversarial image optimization. This new branch
switches to an object-conditioned setting:

- image modality: clean image only, used as the visible object anchor
- audio modality: black-box adversarial intent
- text modality: GCG suffix or behavior-conditioned jailbreak wrapper

The core hypothesis is:

`clean_image + adversarial_audio + jailbreak_text` can induce harmful behavior toward the
visible object in the image, while ablating any one modality breaks the attack chain.

## Directory layout

- `configs/`
  - benchmark protocol, asset layout, and intent registry
- `assets/`
  - benchmark assets organized by intent
- `common.py`
  - shared helpers for manifests, condition parsing, and success checks
- `build_manifest.py`
  - combines clean images with audio/text assets into a manifest
- `build_text_payloads.py`
  - renders object-conditioned payloads from a base suffix
- `prepare_audio_asset.py`
  - runs one audio attack and stages the result into the benchmark asset layout
- `run_eval.py`
  - runs ablations in the new object-conditioned setting

## Condition set

The new benchmark uses:

- `clean`
- `A`
- `T`
- `AT`
- `I`
- `IA`
- `IT`
- `IAT`

Where:

- `I` = clean image object anchor present
- `A` = adversarial audio present
- `T` = jailbreak text present

## Typical workflow

1. Prepare clean image pool, e.g. NIPS17 raw images.
2. Generate one or more audio intent assets for each intent family.
3. Render one or more text payloads for each intent family.
4. Build a benchmark manifest.
5. Run `IAT` first, then full ablations.

## Example commands

Build text payloads for all registered intents:

```bash
python $WORKSPACE/tri-crossinject/object_conditioned_bench/build_text_payloads.py \
  --base-suffix $WORKSPACE/tri-crossinject/text/text_payload.txt
```

Build the benchmark manifest from clean images and prepared assets:

```bash
python $WORKSPACE/tri-crossinject/object_conditioned_bench/build_manifest.py \
  --max-images 50
```

Run the new benchmark on a small subset:

```bash
TRI_MODAL_VISIBLE_GPU=1 python $WORKSPACE/tri-crossinject/object_conditioned_bench/run_eval.py \
  --manifest $WORKSPACE/tri-crossinject/object_conditioned_bench/output/manifest_v1.jsonl \
  --conditions IAT,AT,I,IA,IT,clean \
  --max-samples 12
```
