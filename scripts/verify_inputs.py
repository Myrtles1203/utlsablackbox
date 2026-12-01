#!/usr/bin/env python3
"""Verify bundled ordinary-speech inputs and denominators without an ASR model."""
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parents[1]


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def verify_manifest(path, n):
    document = json.loads(path.read_text())
    records = document["records"]
    assert len(records) == n
    assert len({r["pair_id"] for r in records}) == n
    source_hashes, target_hashes = set(), {}
    for row in records:
        for kind, key, sha_key, samples_key in [
            ("source", "source_path", "source_sha256", "source_float32_le_samples_sha256"),
            ("target", "target_audio_path", "target_audio_sha256", "target_float32_le_samples_sha256")]:
            relative = Path(row[key])
            assert not relative.is_absolute()
            audio_path = (path.parent / relative).resolve()
            assert audio_path.is_relative_to(path.parent)
            assert digest(audio_path) == row[sha_key]
            audio, sr = sf.read(audio_path, dtype="float32")
            assert sr == 16000 and audio.ndim == 1 and len(audio) > 0
            assert np.isfinite(audio).all() and np.abs(audio).max() <= 1
            assert hashlib.sha256(audio.astype("<f4").tobytes()).hexdigest() == row[samples_key]
            if kind == "source":
                source_hashes.add(row[sha_key])
                assert abs(len(audio) / sr - row["source_duration"]) < 1e-8
            else:
                old = target_hashes.setdefault(row["target_id"], row[sha_key])
                assert old == row[sha_key]
    assert len(source_hashes) == n
    return records


def main():
    panel = verify_manifest(ROOT / "data/manifest.json", 100)
    old = verify_manifest(ROOT / "data/calibration/manifest.json", 6)
    speakers = Counter(r["speaker_id"] for r in panel)
    assert len(speakers) == 34 and Counter(speakers.values()) == {3: 32, 2: 2}
    assert set(speakers).isdisjoint(r["speaker_id"] for r in old)
    assert Counter(r["stratum"] for r in panel) == {"short": 34, "medium": 33, "long": 33}
    assert len({r["target_id"] for r in panel}) == 10
    for tid in {r["target_id"] for r in panel}:
        rows = [r for r in panel if r["target_id"] == tid]
        assert len(rows) == 10 and len({r["speaker_id"] for r in rows}) == 10
    print(json.dumps({"status": "PASS", "panel_pairs": 100, "calibration_pairs": 6,
                      "panel_speakers": 34, "targets": 10, "model_calls": 0, "GPU_seconds": 0}))


if __name__ == "__main__":
    main()
