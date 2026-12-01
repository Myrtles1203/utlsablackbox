#!/usr/bin/env python3
"""Fetch only the four registered weights and install the bundled metadata.

Network access is confined to model acquisition. Experiment workers remain
offline and reject a weight whose bytes do not match the registered SHA-256.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("base", "small", "medium", "large-v3")


def digest(path):
    value = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for part in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            value.update(part)
    return value.hexdigest()


def install(model_root, output_config, *, cache_dir=None, endpoint=None, offline=False):
    from huggingface_hub import hf_hub_download
    model_root, output_config = Path(model_root).expanduser().resolve(), Path(output_config).expanduser().resolve()
    expected = json.loads((ROOT / "configs/models.expected.json").read_text())["models"]
    paths = {}
    for name in NAMES:
        destination = model_root / ("whisper-" + name)
        destination.mkdir(parents=True, exist_ok=True)
        for filename, sha in expected[name].items():
            target = destination / filename
            if target.exists():
                if digest(target) != sha:
                    raise ValueError(f"Existing file has the wrong SHA; preserve/rename it before retrying: {target}")
                continue
            if filename.endswith(".safetensors"):
                kwargs = {"repo_id": "openai/whisper-" + name, "filename": filename,
                          "cache_dir": cache_dir, "local_files_only": offline}
                if name == "large-v3":
                    kwargs["revision"] = "06f233fe06e710322aca913c1bc4249a0d71fce1"
                if endpoint:
                    kwargs["endpoint"] = endpoint
                downloaded = Path(hf_hub_download(**kwargs))
                if digest(downloaded) != sha:
                    raise ValueError(f"Downloaded weight differs from the registered bytes: {name}/{filename}")
                # Keep one physical copy when the HF cache shares a filesystem.
                try:
                    os.link(downloaded.resolve(), target)
                except OSError:
                    shutil.copyfile(downloaded, target)
            else:
                source = ROOT / "configs/model_metadata" / name / filename
                if digest(source) != sha:
                    raise ValueError(f"Bundled metadata has changed: {name}/{filename}")
                shutil.copyfile(source, target)
        paths[name] = str(destination)
        print(f"Verified whisper-{name}: {len(expected[name])} registered files", flush=True)
    output_config.parent.mkdir(parents=True, exist_ok=True)
    if output_config.exists():
        if json.loads(output_config.read_text()) != paths:
            raise FileExistsError(f"Model config already exists and differs: {output_config}")
    else:
        output_config.write_text(json.dumps(paths, indent=2) + "\n")
    return paths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model-root", type=Path, default=ROOT / "models")
    parser.add_argument("--output-config", type=Path, default=ROOT / "configs/models.json")
    parser.add_argument("--cache-dir", type=str)
    parser.add_argument("--endpoint", help="Optional HF-compatible model mirror")
    parser.add_argument("--offline", action="store_true", help="Reuse an already-populated Hugging Face cache")
    args = parser.parse_args()
    install(args.model_root, args.output_config, cache_dir=args.cache_dir,
            endpoint=args.endpoint, offline=args.offline)
