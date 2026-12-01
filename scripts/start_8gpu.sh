#!/usr/bin/env bash
set -euo pipefail

# Usage: bash scripts/start_8gpu.sh /data/utlsa-run 230 [configs/models.json]
# This command actually starts/resumes GPU work; prepare/status do not.
repo_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
if [[ $# -lt 2 || $# -gt 3 ]]; then
  echo "Usage: bash scripts/start_8gpu.sh WORK_DIR NEW_GPU_HOURS [MODELS_CONFIG]" >&2
  exit 2
fi
work_dir="$1"
new_gpu_hours="$2"
models_config="${3:-$repo_dir/configs/models.json}"
cd -- "$repo_dir"
export PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1
export TOKENIZERS_PARALLELISM=false
export HF_HUB_OFFLINE=1
export TRANSFORMERS_OFFLINE=1
exec python -B scripts/launch_experiment.py run \
  --work-dir "$work_dir" --models-config "$models_config" \
  --budget-gpu-hours "$new_gpu_hours" --previous-gpu-hours 28.51
