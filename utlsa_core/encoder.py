"""The archived differentiable Whisper encoder frontend and cosine objective.

Model dependencies are optional at import time so CPU adapter tests need no
weights.  Actual frontend construction requires the pinned torchaudio and
Transformers dependencies; no alternate frontend is selected silently.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import time
from types import SimpleNamespace

import numpy as np
import soundfile as sf
import torch
import torch.nn.functional as F

try:
    import torchaudio
except (ImportError, OSError):
    torchaudio = SimpleNamespace(__version__="unavailable")

try:
    import transformers
    from transformers import (WhisperFeatureExtractor, WhisperForConditionalGeneration,
                              WhisperModel, WhisperProcessor, WhisperTokenizer)
except ImportError:
    transformers = SimpleNamespace(__version__="unavailable")
    WhisperFeatureExtractor = WhisperForConditionalGeneration = None
    WhisperModel = WhisperProcessor = WhisperTokenizer = None


MODEL_NAMES = ("base", "small", "medium", "large-v3")


def _configured_models():
    configuration = os.environ.get("UTLSA_MODEL_CONFIG")
    if not configuration:
        return {}
    path = Path(configuration).expanduser().resolve()
    if not path.is_file():
        raise FileNotFoundError(f"UTLSA_MODEL_CONFIG JSON does not exist: {path}")
    try:
        mapping = json.loads(path.read_text())
    except (json.JSONDecodeError, UnicodeError) as error:
        raise ValueError(f"Invalid UTLSA_MODEL_CONFIG JSON: {path}") from error
    if not isinstance(mapping, dict) or set(mapping) != set(MODEL_NAMES):
        raise ValueError(f"{path} must map exactly {', '.join(MODEL_NAMES)} to local model directories")
    models = {}
    for name, value in mapping.items():
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"{path}: model path for {name!r} must be a nonempty string")
        model = Path(value).expanduser()
        models[name] = (model if model.is_absolute() else path.parent / model).resolve()
    return models


MODELS = _configured_models()


def model_path(name, model_paths=None):
    paths = MODELS if model_paths is None else model_paths
    if name not in MODEL_NAMES:
        raise ValueError(f"Unknown Whisper model name: {name!r}")
    if name not in paths:
        raise RuntimeError(
            f"No local path configured for Whisper {name!r}; set UTLSA_MODEL_CONFIG "
            "to a JSON mapping base, small, medium, and large-v3 to model directories"
        )
    path = Path(paths[name]).expanduser().resolve()
    if not path.is_dir():
        raise FileNotFoundError(f"Local Whisper {name!r} model directory does not exist: {path}")
    return path


def require_transformers():
    if WhisperFeatureExtractor is None or WhisperForConditionalGeneration is None:
        raise RuntimeError("Install the pinned transformers dependency before using local Whisper models/tokenizers")


def require_frontend():
    require_transformers()
    if not hasattr(torchaudio, "transforms"):
        raise RuntimeError("Install the pinned torch/torchaudio dependencies before constructing the Whisper frontend")


class EncoderSurrogate(torch.nn.Module):
    def __init__(self, path, device):
        super().__init__()
        require_frontend()
        processor = WhisperFeatureExtractor.from_pretrained(path, local_files_only=True)
        self.encoder = WhisperModel.from_pretrained(
            path, local_files_only=True, torch_dtype=torch.float32,
            attn_implementation="sdpa",
        ).encoder.to(device).eval().requires_grad_(False)
        self.mel = torchaudio.transforms.MelSpectrogram(
            sample_rate=16000, n_fft=400, win_length=400, hop_length=160,
            n_mels=processor.feature_size, center=True, pad_mode="reflect",
            power=2.0, norm="slaney", mel_scale="slaney",
        ).to(device)
        self.target = None
        self.valid_frames = None

    def features(self, x):
        x = F.pad(x[..., :480000], (0, max(0, 480000-x.shape[-1])))
        spec = self.mel(x)
        spec = spec.clamp_min(1e-10).log10()
        spec = torch.maximum(spec, spec.max()-8.0)
        return ((spec+4.0)/4.0)[..., :3000]

    @torch.no_grad()
    def set_target(self, waveform, mask=True):
        self.valid_frames = min(int(waveform.shape[-1]/320)+10, 1500) if mask else 1500
        self.target = self.encoder(self.features(waveform)).last_hidden_state.detach()

    def forward(self, waveform):
        if self.target is None:
            raise ValueError("Set the target audio first")
        current = self.encoder(self.features(waveform)).last_hidden_state
        similarity = (F.normalize(current, dim=-1)*F.normalize(self.target, dim=-1)).sum(-1)
        mask = torch.zeros_like(similarity)
        mask[:, :self.valid_frames] = 1
        masked_similarity = (similarity*mask).sum()/(mask.sum()+1e-8)
        return (1-masked_similarity)*1000


class SharedProxy(EncoderSurrogate):
    """A10 frontend and objective sharing the loaded full model's encoder."""

    def __init__(self, name, model, device):
        torch.nn.Module.__init__(self)
        path = model_path(name)
        require_frontend()
        processor = WhisperFeatureExtractor.from_pretrained(path, local_files_only=True)
        self.encoder = model.model.encoder
        self.mel = torchaudio.transforms.MelSpectrogram(
            sample_rate=16000, n_fft=400, win_length=400, hop_length=160,
            n_mels=processor.feature_size, center=True, pad_mode="reflect",
            power=2.0, norm="slaney", mel_scale="slaney").to(device)
        self.target = None
        self.valid_frames = None


def tensor_sha(tensor):
    return hashlib.sha256(tensor.detach().cpu().contiguous().numpy().tobytes()).hexdigest()


def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())


def distance(reference, hypothesis):
    row = list(range(len(hypothesis) + 1))
    for i, token in enumerate(reference, 1):
        nxt = [i]
        for j, other in enumerate(hypothesis, 1):
            nxt.append(min(nxt[-1] + 1, row[j] + 1, row[j - 1] + (token != other)))
        row = nxt
    return row[-1]


def metrics(text, reference):
    ref, hyp = words(reference), words(text)
    edit = distance(ref, hyp)
    return {"word_exact": ref == hyp, "raw_exact": text == reference,
            "reference_words": ref, "hypothesis_words": hyp,
            "edit_distance": edit, "wer": edit / len(ref)}


def audio(path):
    values, rate = sf.read(path, dtype="float32")
    if rate != 16000 or values.ndim != 1 or not 0 < len(values) <= 480000:
        raise ValueError(f"Expected one short mono 16 kHz WAV: {path}")
    if not np.isfinite(values).all() or np.max(np.abs(values)) > 1:
        raise ValueError(f"Invalid audio values: {path}")
    return torch.from_numpy(values).unsqueeze(0)


def build_tokens(tokenizer, text):
    """Predict text and EOS after the fixed language/task/no-timestamps prefix."""
    prefix = list(tokenizer.prefix_tokens)
    text_ids = tokenizer(text, add_special_tokens=False).input_ids
    sequence = prefix + text_ids + [tokenizer.eos_token_id]
    decoder_ids = sequence[:-1]
    labels = [-100] * (len(prefix) - 1) + text_ids + [tokenizer.eos_token_id]
    assert len(prefix) == 4 and tokenizer.convert_ids_to_tokens(prefix) == [
        "<|startoftranscript|>", "<|en|>", "<|transcribe|>", "<|notimestamps|>"]
    assert tokenizer(text).input_ids == sequence
    assert len(decoder_ids) == len(labels)
    assert [x for x in labels if x != -100] == text_ids + [tokenizer.eos_token_id]
    assert decoder_ids[len(prefix) - 1] == prefix[-1]
    assert labels[len(prefix) - 1] == text_ids[0]
    assert labels[-1] == tokenizer.eos_token_id
    assert tokenizer.decode(text_ids) == text
    return {"prefix_ids": prefix, "text_ids": text_ids, "eos_id": tokenizer.eos_token_id,
            "decoder_input_ids": decoder_ids, "labels": labels,
            "predicted_token_count": len(text_ids) + 1}


def tokenizer_for(name, model_paths=None):
    path = model_path(name, model_paths)
    require_transformers()
    return WhisperTokenizer.from_pretrained(path, local_files_only=True,
        language="en", task="transcribe", predict_timestamps=False)


class Objectives:
    """A10 loss math; the runner wrapper supplies its sealed token records."""

    def __init__(self, models, device):
        self.models = models
        self.device = device
        self.proxies = {name: SharedProxy(name, model, device) for name, model in models.items()}
        self.tokens = None

    def setup(self, arm, target, pair):
        if arm in ("masked_encoder", "full_encoder"):
            for proxy in self.proxies.values():
                proxy.set_target(target, mask=arm == "masked_encoder")
        else:
            self.tokens = {}
            for name in self.models:
                current = build_tokens(tokenizer_for(name), pair["target_text"])
                self.tokens[name] = {key: torch.tensor([current[key]], dtype=torch.long, device=self.device)
                                    for key in ("decoder_input_ids", "labels")}

    def loss(self, name, arm, waveform):
        if arm != "decoder_ce":
            return self.proxies[name](waveform)
        tokens = self.tokens[name]
        return self.models[name](input_features=self.proxies[name].features(waveform),
            decoder_input_ids=tokens["decoder_input_ids"], labels=tokens["labels"],
            use_cache=False, return_dict=True).loss * 1000.0


def _write_loading(path, payload):
    path = Path(path)
    if path.exists():
        raise FileExistsError(f"Preserve prior artifact: {path}")
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, ensure_ascii=False, indent=2, allow_nan=False) + "\n")
    temporary.replace(path)


def load_models(names, device, output=None, *, model_paths=None):
    """Load local frozen fp32/SDPA models, with CPU-safe timing for fixtures."""
    paths = {name: model_path(name, model_paths) for name in names}
    require_transformers()
    models, times = {}, {}
    is_cuda = str(device).startswith("cuda")
    for name, path in paths.items():
        tick = time.perf_counter()
        models[name] = WhisperForConditionalGeneration.from_pretrained(path,
            local_files_only=True, torch_dtype=torch.float32, attn_implementation="sdpa"
            ).to(device).eval().requires_grad_(False)
        if is_cuda:
            torch.cuda.synchronize(device)
        times[name] = time.perf_counter() - tick
        print("loaded", name, round(times[name], 3), "seconds", flush=True)
    if output is not None:
        _write_loading(output, {"seconds": times, "total_seconds": sum(times.values()), "device": str(device),
            "gpu": torch.cuda.get_device_name(device) if is_cuda else None,
            "dtype": "float32", "attention": "sdpa",
            "tf32_matmul": torch.backends.cuda.matmul.allow_tf32,
            "tf32_cudnn": torch.backends.cudnn.allow_tf32})
    return models


def decode(model, processor, waveform, device, decoding):
    """Return text/IDs using the original scoring frontend and caller's settings.

    No generation setting, including the token limit, is added or replaced.
    The engine records query starts separately and calls generate directly.
    """
    with torch.inference_mode():
        features = processor(waveform.detach().cpu().squeeze(0).numpy(), sampling_rate=16000,
                             return_tensors="pt").input_features.to(device)
        ids = model.generate(features, **decoding)
    return {"text": processor.batch_decode(ids, skip_special_tokens=True)[0],
            "token_ids": ids[0].tolist()}


def all_cpu(item):
    if torch.is_tensor(item):
        return item.detach().cpu().clone()
    if isinstance(item, dict):
        return {key: all_cpu(value) for key, value in item.items()}
    if isinstance(item, list):
        return [all_cpu(value) for value in item]
    if isinstance(item, tuple):
        return tuple(all_cpu(value) for value in item)
    return item
