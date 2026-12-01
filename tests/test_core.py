"""Portable CPU fixtures: no Whisper weights, ASR calls, or CUDA allocation.

Original-source parity is checked against the independently computed AST and
file digests shipped in PROVENANCE.json. No historical project is needed.
"""
from __future__ import annotations

import ast
from contextlib import contextmanager
import hashlib
import io
import json
import math
import os
from pathlib import Path
import random
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

EXPORT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXPORT))
from utlsa_core import backend, encoder, loss_backend
from utlsa_core.rge_adapter import DGWEAdapter, EnsembleConfig, RGEAdapter

torch = backend.torch
F = torch.nn.functional
NAMES = ("base", "small", "medium")


def definition(path, name):
    body = ast.parse(path.read_text()).body
    for part in name.split("."):
        node = next(node for node in body
                    if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and node.name == part)
        body = node.body
    return node


def body_sha(path, name):
    statements = definition(path, name).body
    if (statements and isinstance(statements[0], ast.Expr)
            and isinstance(statements[0].value, ast.Constant)
            and isinstance(statements[0].value.value, str)):
        statements = statements[1:]
    return hashlib.sha256(ast.dump(ast.Module(body=statements, type_ignores=[])).encode()).hexdigest()


def serialized(state):
    buffer = io.BytesIO()
    torch.save(state, buffer)
    buffer.seek(0)
    return torch.load(buffer, map_location="cpu", weights_only=True)


class FakeMel(torch.nn.Module):
    """A small differentiable spectral fixture, independent of torchaudio."""

    def __init__(self, **kwargs):
        super().__init__()
        self.arguments = kwargs

    def forward(self, waveform):
        frames = waveform.reshape(*waveform.shape[:-1], 3000, 160).mean(-1)
        spec = torch.stack((frames.square() + 1e-10,
                            (frames + .3).square() + 1e-10,
                            (frames - .2).square() + 1e-10), dim=-2)
        return F.pad(spec, (0, 1), mode="replicate")


class FakeEncoder(torch.nn.Module):
    def forward(self, features):
        return SimpleNamespace(last_hidden_state=features[..., ::2].transpose(1, 2))


class FakeModel(torch.nn.Module):
    def __init__(self):
        super().__init__()
        self.anchor = torch.nn.Parameter(torch.tensor(.1))
        self.model = SimpleNamespace(encoder=FakeEncoder())
        self.calls = []

    def forward(self, *, input_features, decoder_input_ids, labels, use_cache, return_dict):
        self.calls.append({"decoder_input_ids": decoder_input_ids.clone(), "labels": labels.clone(),
                           "use_cache": use_cache, "return_dict": return_dict})
        context = input_features[..., :17].mean((1, 2))
        classes = torch.arange(10, dtype=input_features.dtype)
        logits = ((context[:, None, None] + self.anchor) * torch.linspace(-.7, .9, 10)
                  + (decoder_input_ids[..., None] + classes).sin() * .2)
        loss = F.cross_entropy(logits.flatten(0, 1), labels.flatten(), ignore_index=-100)
        return SimpleNamespace(loss=loss, logits=logits)


class FakeTokenizer:
    prefix_tokens = [1, 2, 3, 4]
    eos_token_id = 7

    def __call__(self, text, add_special_tokens=True):
        assert text == "target words"
        return SimpleNamespace(input_ids=([1, 2, 3, 4, 5, 6, 7] if add_special_tokens else [5, 6]))

    def convert_ids_to_tokens(self, ids):
        assert ids == self.prefix_tokens
        return ["<|startoftranscript|>", "<|en|>", "<|transcribe|>", "<|notimestamps|>"]

    def decode(self, ids):
        assert ids == [5, 6]
        return "target words"


class FakeClock:
    def __init__(self):
        self.reserves = []

    def check(self, reserve):
        self.reserves.append(reserve)


def bare_proxy(proxy_type=encoder.EncoderSurrogate):
    proxy = proxy_type.__new__(proxy_type)
    torch.nn.Module.__init__(proxy)
    proxy.mel, proxy.encoder = FakeMel(), FakeEncoder()
    proxy.target = proxy.valid_frames = None
    return proxy


@contextmanager
def fake_frontend(root):
    paths = {name: root / name for name in encoder.MODEL_NAMES}
    for path in paths.values():
        path.mkdir(exist_ok=True)
    extractor = SimpleNamespace(from_pretrained=lambda *args, **kwargs: SimpleNamespace(feature_size=3))
    with (patch.object(encoder, "MODELS", paths), patch.object(backend, "MODELS", paths),
          patch.object(encoder, "WhisperFeatureExtractor", extractor),
          patch.object(encoder, "WhisperForConditionalGeneration", FakeModel),
          patch.object(encoder, "torchaudio", SimpleNamespace(transforms=SimpleNamespace(MelSpectrogram=FakeMel))),
          patch.object(encoder, "tokenizer_for", side_effect=AssertionError("Frozen setup must not load a tokenizer"))):
        yield paths


class CoreTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        torch.set_num_threads(1)

    def tearDown(self):
        self.assertFalse(torch.cuda.is_initialized())

    def assert_state_equal(self, left, right):
        self.assertIs(type(left), type(right))
        if torch.is_tensor(left):
            torch.testing.assert_close(left, right, rtol=0, atol=0)
        elif isinstance(left, dict):
            self.assertEqual(left.keys(), right.keys())
            for key in left:
                self.assert_state_equal(left[key], right[key])
        elif isinstance(left, (tuple, list)):
            self.assertEqual(len(left), len(right))
            for first, second in zip(left, right):
                self.assert_state_equal(first, second)
        else:
            self.assertEqual(left, right)

    def test_import_without_models_does_not_load_asr_or_initialize_cuda(self):
        program = """
import json
import torch
from transformers import (WhisperFeatureExtractor, WhisperModel, WhisperProcessor,
                          WhisperTokenizer, WhisperForConditionalGeneration)
def forbidden(*args, **kwargs):
    raise AssertionError('ASR loading forbidden in import fixture')
for cls in (WhisperFeatureExtractor, WhisperModel, WhisperProcessor, WhisperTokenizer,
            WhisperForConditionalGeneration):
    cls.from_pretrained = forbidden
torch.cuda.init = forbidden
from utlsa_core import backend, loss_backend
print(json.dumps({'models': backend.MODELS, 'cuda': torch.cuda.is_initialized(),
                  'core': backend.__file__, 'loss': loss_backend.__file__}))
"""
        environment = {**os.environ, "PYTHONPATH": str(EXPORT), "PYTHONDONTWRITEBYTECODE": "1"}
        environment.pop("UTLSA_MODEL_CONFIG", None)
        with tempfile.TemporaryDirectory() as temporary:
            result = subprocess.run([sys.executable, "-B", "-c", program], cwd=temporary, env=environment,
                                    text=True, capture_output=True, check=True)
        report = json.loads(result.stdout.splitlines()[-1])
        self.assertEqual(report["models"], {})
        self.assertFalse(report["cuda"])
        self.assertEqual(Path(report["core"]), EXPORT / "utlsa_core/backend.py")
        self.assertEqual(Path(report["loss"]), EXPORT / "utlsa_core/loss_backend.py")
        for name in ("transformers", "torchaudio", "decode", "load_models", "tokenizer_for", "build_tokens",
                     "EncoderSurrogate", "Objectives", "audio", "tensor_sha", "all_cpu", "metrics"):
            self.assertTrue(hasattr(backend.helpers, name), name)

    def test_artifact_and_runner_helper_imports_need_only_standard_library(self):
        program = """
import builtins
original = builtins.__import__
def forbid_ml(name, *args, **kwargs):
    if name.split('.')[0] in ('torch', 'torchaudio', 'transformers', 'numpy', 'soundfile'):
        raise AssertionError('Unexpected ML import: ' + name)
    return original(name, *args, **kwargs)
builtins.__import__ = forbid_ml
from utlsa_core import artifacts, runner_helpers
print('standard-library-only')
"""
        environment = {**os.environ, "PYTHONPATH": str(EXPORT), "PYTHONDONTWRITEBYTECODE": "1"}
        with tempfile.TemporaryDirectory() as temporary:
            result = subprocess.run([sys.executable, "-B", "-c", program], cwd=temporary, env=environment,
                                    text=True, capture_output=True, check=True)
        self.assertEqual(result.stdout.strip(), "standard-library-only")

    def test_model_config_relative_directories_symlinks_and_missing_paths(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            configuration = root / "config/models.json"
            configuration.parent.mkdir()
            snapshot = root / "cache/snapshot"
            snapshot.mkdir(parents=True)
            (root / "cache/blob").write_bytes(b"synthetic weights")
            (snapshot / "model.safetensors").symlink_to("../blob")
            (root / "local-base").symlink_to(snapshot, target_is_directory=True)
            mapping = {name: "../cache/snapshot" for name in encoder.MODEL_NAMES}
            mapping["base"] = "../local-base"
            configuration.write_text(json.dumps(mapping))
            with patch.dict(os.environ, {"UTLSA_MODEL_CONFIG": str(configuration)}):
                paths = encoder._configured_models()
            self.assertEqual(set(paths), set(encoder.MODEL_NAMES))
            self.assertTrue(all(path == snapshot for path in paths.values()))
            self.assertEqual(encoder.model_path("base", paths), snapshot)
            self.assertEqual((paths["base"] / "model.safetensors").read_bytes(), b"synthetic weights")
            with self.assertRaisesRegex(FileNotFoundError, "base.*does not exist.*absent"):
                encoder.tokenizer_for("base", {"base": root / "absent"})
            with self.assertRaisesRegex(FileNotFoundError, "base.*does not exist.*absent"):
                encoder.load_models(["base"], "cpu", model_paths={"base": root / "absent"})
            with self.assertRaisesRegex(RuntimeError, "UTLSA_MODEL_CONFIG"):
                encoder.tokenizer_for("base", {})
            mapping["base"] = {"path": "../cache/snapshot"}
            configuration.write_text(json.dumps(mapping))
            with patch.dict(os.environ, {"UTLSA_MODEL_CONFIG": str(configuration)}):
                with self.assertRaisesRegex(ValueError, "base.*nonempty string"):
                    encoder._configured_models()

    def test_loader_and_tokenizer_preserve_original_fp32_sdpa_english_settings(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            paths = {name: root for name in encoder.MODEL_NAMES}
            model = FakeModel()
            with (patch.object(backend, "MODELS", paths),
                  patch.object(encoder, "WhisperForConditionalGeneration") as factory,
                  patch.object(encoder, "WhisperTokenizer") as tokenizer,
                  patch.object(torch.cuda, "synchronize", side_effect=AssertionError("No CUDA in CPU fixture"))):
                factory.from_pretrained.return_value = model
                loaded = backend.helpers.load_models(["base"], "cpu", root / "loading.json")
                factory.from_pretrained.assert_called_once_with(root, local_files_only=True,
                    torch_dtype=torch.float32, attn_implementation="sdpa")
                self.assertIs(loaded["base"], model)
                self.assertFalse(model.training)
                self.assertTrue(all(not parameter.requires_grad for parameter in model.parameters()))
                backend.helpers.tokenizer_for("base")
                tokenizer.from_pretrained.assert_called_once_with(root, local_files_only=True,
                    language="en", task="transcribe", predict_timestamps=False)
            loading = json.loads((root / "loading.json").read_text())
            self.assertEqual((loading["dtype"], loading["attention"], loading["device"]),
                             ("float32", "sdpa", "cpu"))
            self.assertIsNone(loading["gpu"])

    def test_token_alignment_keeps_eos_and_masks_only_forced_prefix(self):
        tokens = encoder.build_tokens(FakeTokenizer(), "target words")
        self.assertEqual(tokens["decoder_input_ids"], [1, 2, 3, 4, 5, 6])
        self.assertEqual(tokens["labels"], [-100, -100, -100, 5, 6, 7])
        self.assertEqual(tokens["predicted_token_count"], 3)
        self.assertEqual(tokens["eos_id"], 7)

    def test_frontend_clipping_padding_prefix_cosine_and_audio_gradient(self):
        current = bare_proxy()
        source = torch.linspace(-.23, .29, 16123, dtype=torch.float64).unsqueeze(0)
        target = torch.linspace(.1, -.13, 801, dtype=torch.float64).unsqueeze(0)
        first = source.clone().requires_grad_()
        self.assertEqual(current.features(first).shape, (1, 3, 3000))
        padded = torch.cat((source, torch.zeros(1, 480000-source.shape[-1], dtype=source.dtype)), dim=-1)
        self.assert_state_equal(current.features(first), current.features(padded))
        silence_features = current.features(torch.zeros(1, 1600, dtype=torch.float64))
        expected_bands = torch.tensor([(math.log10(.09)-8+4)/4,
                                       (math.log10(.09)+4)/4,
                                       (math.log10(.04)+4)/4], dtype=torch.float64)
        torch.testing.assert_close(silence_features[0, :, 0], expected_bands, rtol=1e-8, atol=1e-8)
        for masked in (True, False):
            current.set_target(target, mask=masked)
            self.assertEqual(current.valid_frames, 12 if masked else 1500)
            self.assertFalse(current.target.requires_grad)
            current_loss = current(first)
            similarities = F.cosine_similarity(current.features(first)[..., ::2],
                                                current.features(target)[..., ::2], dim=1)
            expected_loss = (1-similarities[:, :current.valid_frames].sum()
                             / (current.valid_frames+1e-8)) * 1000
            torch.testing.assert_close(current_loss, expected_loss, rtol=1e-10, atol=1e-10)
            actual_gradient, = torch.autograd.grad(current_loss, first)
            self.assertGreater(actual_gradient.abs().sum().item(), 0)
            direction = torch.zeros_like(source)
            direction[..., :160] = 1
            h = 1e-4
            finite_difference = (current(source+h*direction)-current(source-h*direction))/(2*h)
            torch.testing.assert_close((actual_gradient*direction).sum(), finite_difference, rtol=1e-5, atol=1e-7)
        for length in (1, 319, 320, 16000, 480000):
            current.set_target(torch.zeros(1, length))
            self.assertEqual(current.valid_frames, min(length // 320 + 10, 1500))
        long_audio = torch.linspace(-.1, .4, 480321).unsqueeze(0).requires_grad_()
        self.assert_state_equal(current.features(long_audio), current.features(long_audio[..., :480000]))
        current.features(long_audio).sum().backward()
        self.assertTrue(torch.equal(long_audio.grad[..., 480000:], torch.zeros(1, 321)))

    def test_three_routes_frozen_tokens_clock_hooks_and_serialized_adam_resume(self):
        source = torch.linspace(-.23, .29, 1600).unsqueeze(0)
        target = torch.linspace(.1, -.13, 801).unsqueeze(0)
        token = encoder.build_tokens(FakeTokenizer(), "target words")
        frozen = {name: {"pair": token} for name in NAMES}
        config = {"epsilon": .05, "utlsa_step_size": .0015, "surrogates": list(NAMES)}
        with tempfile.TemporaryDirectory() as temporary, fake_frontend(Path(temporary)):
            for method in ("utlsa", "ce_sum", "full_frame"):
                with self.subTest(method=method):
                    models = {name: FakeModel().eval().requires_grad_(False) for name in NAMES}
                    events, clock = [], FakeClock()
                    record = lambda event, name, **details: events.append((event, name, details))
                    module = backend if method == "utlsa" else loss_backend
                    objectives = module.Objectives(models, "cpu", frozen, record, clock, minimum_reserve=1.25)
                    objectives.setup(method, target, "pair")
                    self.assertIs(objectives.frozen_tokens, frozen)
                    self.assertTrue(all(proxy.encoder is models[name].model.encoder
                                        for name, proxy in objectives.proxies.items()))
                    if method == "ce_sum":
                        self.assertEqual(events, [])
                        for name in NAMES:
                            self.assertEqual(objectives.tokens[name]["labels"].tolist(), [token["labels"]])
                            wave = source.clone().requires_grad_()
                            actual = objectives.loss(name, "decoder_ce", wave)
                            expected = models[name](input_features=objectives.proxies[name].features(wave),
                                **objectives.tokens[name], use_cache=False, return_dict=True).loss * 1000.0
                            self.assert_state_equal(actual, expected)
                            self.assertEqual(models[name].calls[-1]["labels"][0, -1].item(), 7)
                    else:
                        self.assertEqual(sum(event == "target_encoder_forward_completed" for event, _, _ in events), 3)
                        expected_frames = 12 if method == "utlsa" else 1500
                        self.assertTrue(all(proxy.valid_frames == expected_frames for proxy in objectives.proxies.values()))
                    initial = torch.full_like(source, .002)
                    continuous = (backend.UTLSAAdapter(source, initial, config) if method == "utlsa" else
                                  loss_backend.LossAdapter(method, source, initial, config))
                    def step(adapter):
                        return (adapter.step(objectives, smoke=True) if method == "utlsa" else
                                adapter.step(lambda name, wave: objectives.loss(name, "decoder_ce", wave)))
                    step(continuous)
                    checkpoint = serialized(continuous.state_dict())
                    self.assertTrue(checkpoint["optimizer"]["state"])
                    restored = (backend.UTLSAAdapter(source, torch.zeros_like(source), config) if method == "utlsa" else
                                loss_backend.LossAdapter(method, source, torch.zeros_like(source), config))
                    restored.load_state_dict(checkpoint)
                    first_diagnostics, second_diagnostics = step(continuous), step(restored)
                    self.assertEqual(first_diagnostics, second_diagnostics)
                    self.assert_state_equal(continuous.state_dict(), restored.state_dict())
                    backend.validate_waveform(source, restored.waveform(), config["epsilon"])
                    self.assertEqual(restored.steps, 2)
                    self.assertTrue(all(value == 1.25 for value in clock.reserves))
                    for name in NAMES:
                        backwards = [event for event, proxy, _ in events
                                     if proxy == name and event == "objective_backward_started"]
                        self.assertEqual(len(backwards), 3)
                    self.assertTrue(all(parameter.grad is None for model in models.values() for parameter in model.parameters()))

    def test_projected_adam_accumulation_boost_and_restoration(self):
        source = torch.tensor([[1., -1., .1, -.3]])
        initial = torch.tensor([[.02, -.02, .01, -.01]])
        config = {"epsilon": .05, "utlsa_step_size": .003, "surrogates": list(NAMES)}
        class Objective:
            def loss(self, name, arm, waveform):
                assert arm == "masked_encoder"
                return ((waveform - {"base": .9, "small": -.3, "medium": .2}[name]) ** 2).mean() * 1e-9
        actual = backend.UTLSAAdapter(source, initial, config)
        expected_delta = initial.clone().requires_grad_()
        expected_adam = torch.optim.Adam([expected_delta], lr=config["utlsa_step_size"])
        expected_boosts = 0
        for step in range(21):
            # Analytic derivative of the three quadratic proxy losses.
            gradient = (2e-9/source.numel()) * (3*(source+expected_delta.detach())-.8)
            mean_before_boost = gradient.abs().mean().item()
            if step % 20 == 0 and mean_before_boost < 1e-7:
                gradient = gradient * 1e5
                expected_boosts += 1
            expected_delta.grad = gradient
            expected_adam.step()
            with torch.no_grad():
                lower = torch.maximum(torch.full_like(source, -.05), -1-source)
                upper = torch.minimum(torch.full_like(source, .05), 1-source)
                expected_delta.copy_(expected_delta.maximum(lower).minimum(upper))
            diagnostics = actual.step(Objective(), smoke=step < 2)
            self.assertAlmostEqual(diagnostics["gradient_abs_mean_before_boost"], mean_before_boost, delta=1e-15)
            self.assertEqual(actual.boosts, expected_boosts)
            torch.testing.assert_close(actual.delta, expected_delta, rtol=1e-5, atol=1e-7)
            if step == 7:
                state = serialized(actual.state_dict())
                actual = backend.UTLSAAdapter(source, torch.zeros_like(source), config)
                actual.load_state_dict(state)
        self.assertEqual(actual.boosts, 2)
        self.assertEqual(actual.steps, 21)
        backend.validate_waveform(source, actual.waveform(), .05)

    def test_loss_checkpoint_identity_and_pristine_initializer(self):
        source = torch.zeros(1, 16)
        config = {"epsilon": .05, "utlsa_step_size": .0015, "surrogates": list(NAMES)}
        pristine = backend.UTLSAAdapter(source, torch.full_like(source, .001), config).state_dict()
        ce = loss_backend.make_adapter("ce_sum", source, serialized(pristine), config)
        self.assertEqual(ce.steps, 0)
        ce.step(lambda name, waveform: (waveform - .2).square().mean())
        with self.assertRaisesRegex(ValueError, "Mechanism checkpoint identity"):
            loss_backend.LossAdapter("full_frame", source, pristine["delta"], config).load_state_dict(ce.state_dict())
        optimized = backend.UTLSAAdapter(source, pristine["delta"], config)
        optimized.step(SimpleNamespace(loss=lambda name, arm, waveform: (waveform - .2).square().mean()))
        with self.assertRaisesRegex(ValueError, "optimized UTLSA"):
            ce.load_state_dict(optimized.state_dict())

    def test_rge_dgwe_stochastic_serialized_resume_and_independent_rng(self):
        source = torch.tensor([[.999, -.999, .25, -.31, .04, -.02]], dtype=torch.float64)
        process_torch, process_python = torch.get_rng_state().clone(), random.getstate()
        def objective(name, waveform):
            scale = {"base": 1., "small": 2., "medium": 3.}[name]
            return ((waveform - scale * .12).square() + .1 * (waveform * scale).sin()).sum() * 1000
        for adapter_type in (RGEAdapter, DGWEAdapter):
            with self.subTest(method=adapter_type.method):
                actual = adapter_type(source, config=EnsembleConfig(epsilon=.05), seed=123)
                expected = adapter_type(source, config=EnsembleConfig(epsilon=.05), seed=123)
                for step in range(4):
                    self.assertEqual(actual.step(objective), expected.step(objective))
                    self.assert_state_equal(actual.state_dict(), expected.state_dict())
                    if step == 1:
                        restored = adapter_type(source, config=EnsembleConfig(epsilon=.05), seed=999)
                        restored.load_state_dict(serialized(actual.state_dict()))
                        actual = restored
                self.assertEqual(actual.grad_calls, 60)
                self.assertEqual(actual.loss_calls, 60)
                backend.validate_waveform(source, actual.waveform(), .05)
        self.assert_state_equal(torch.get_rng_state(), process_torch)
        self.assertEqual(random.getstate(), process_python)

    def test_rge_dropout_chain_and_dgwe_momentum_weight_oracles(self):
        mask = torch.tensor([[1., 0., 1., 0., 1., 0.]], dtype=torch.float64)
        noise = torch.tensor([[.01, .03, -.02, .04, -.01, -.02]], dtype=torch.float64)
        source = torch.tensor([[.15, -.23, .35, -.42, .12, -.08]], dtype=torch.float64)
        target = torch.tensor([[.40, .70, -.60, .60, .50, -.50]], dtype=torch.float64)
        class FixedAugmentation(RGEAdapter):
            def _augment(self, waveform):
                return mask*waveform+noise
        adapter = FixedAugmentation(source, seed=3)
        diagnostics = adapter.step(lambda name, waveform: .5*(waveform-target).square().sum())
        analytical = mask*(mask*source+noise-target)
        normalized = analytical/analytical.abs().mean()
        for momentum in adapter.state_dict()["momenta"].values():
            torch.testing.assert_close(momentum, normalized, rtol=1e-14, atol=1e-14)
        change = adapter.waveform()-source
        self.assertTrue(torch.equal(change[mask == 0], torch.zeros(3, dtype=torch.float64)))
        expected = -analytical.sign()*adapter.config.learning_rate/(1+adapter.config.adam_epsilon)
        torch.testing.assert_close(change, expected, rtol=1e-12, atol=1e-14)
        self.assertEqual((diagnostics["loss_calls"], diagnostics["grad_calls"]), (15, 15))
        self.assertEqual(sum(diagnostics["weights"].values()), 1)
        vectors = {"base": torch.tensor([[1., 1.]], dtype=torch.float64),
                   "small": torch.tensor([[2., 0.]], dtype=torch.float64),
                   "medium": torch.tensor([[-1., -1.]], dtype=torch.float64)}
        weighted = DGWEAdapter(torch.zeros(1, 2, dtype=torch.float64), seed=9,
            config=EnsembleConfig(dropout_p=0, noise_amplitude=0))
        first = weighted.step(lambda name, wave: (vectors[name]*wave).sum())
        second = weighted.step(lambda name, wave: (vectors[name]*wave).sum())
        self.assertAlmostEqual(first["weights"]["base"]/first["weights"]["small"], math.exp(2-math.sqrt(2)), places=12)
        self.assertAlmostEqual(second["weights"]["base"]/second["weights"]["small"], math.exp(4-2*math.sqrt(2)), places=12)
        self.assertEqual(second["cumulative_grad_calls"], 30)

    def test_decode_passes_registered_settings_without_adding_token_limit(self):
        seen = {}
        class Processor:
            def __call__(self, waveform, **kwargs):
                seen["audio"], seen["frontend"] = waveform, kwargs
                return SimpleNamespace(input_features=torch.tensor([[[.1, .2]]]))
            def batch_decode(self, ids, **kwargs):
                seen["decode"] = kwargs
                return ["target words"]
        class Model:
            def generate(self, features, **kwargs):
                seen["settings"], seen["features"] = kwargs, features
                self.training = torch.is_grad_enabled()
                return torch.tensor([[1, 5, 6, 7]])
        model, processor = Model(), Processor()
        decoding = {"language": "en", "task": "transcribe", "do_sample": False, "num_beams": 1,
                    "max_new_tokens": 128, "return_timestamps": False}
        result = backend.helpers.decode(model, processor, torch.zeros(1, 800), "cpu", decoding)
        self.assertEqual(result, {"text": "target words", "token_ids": [1, 5, 6, 7]})
        self.assertEqual(seen["settings"], decoding)
        self.assertEqual(seen["frontend"], {"sampling_rate": 16000, "return_tensors": "pt"})
        self.assertEqual(seen["decode"], {"skip_special_tokens": True})
        self.assertFalse(model.training)
        no_limit = {key: value for key, value in decoding.items() if key != "max_new_tokens"}
        backend.helpers.decode(model, processor, torch.zeros(1, 800), "cpu", no_limit)
        self.assertEqual(seen["settings"], no_limit)

    def test_rng_and_cpu_state_copy_restore(self):
        before = backend.rng_state("cpu")
        try:
            backend.seed_rng(37, "cpu")
            checkpoint = backend.rng_state("cpu")
            first = (random.random(), backend.np.random.random(), torch.rand(4))
            backend.restore_rng(checkpoint, "cpu")
            second = (random.random(), backend.np.random.random(), torch.rand(4))
            self.assertEqual(first[:2], second[:2])
            self.assert_state_equal(first[2], second[2])
            tensor = torch.ones(4, requires_grad=True)
            copied = encoder.all_cpu({"nested": [tensor, (tensor,)]})
            self.assertFalse(copied["nested"][0].requires_grad)
            copied["nested"][0].zero_()
            self.assertTrue(torch.equal(tensor, torch.ones(4)))
            self.assertTrue(torch.equal(copied["nested"][1][0], torch.ones(4)))
        finally:
            backend.restore_rng(before, "cpu")

    def test_provenance_file_hashes_and_original_body_ast_are_computed(self):
        core = EXPORT / "utlsa_core"
        provenance = json.loads((core / "PROVENANCE.json").read_text())
        self.assertEqual(set(provenance["portable_files"]),
                         {str(path.relative_to(core)) for path in core.rglob("*.py")})
        for relative, expected in provenance["portable_files"].items():
            self.assertEqual("sha256:" + hashlib.sha256((core / relative).read_bytes()).hexdigest(), expected, relative)
        for relative, expected in provenance["portable_test_files"].items():
            self.assertEqual("sha256:" + hashlib.sha256((EXPORT / relative).read_bytes()).hexdigest(), expected, relative)
        for name, record in provenance["body_ast"].items():
            actual = body_sha(core / record["portable_file"], record["portable_symbol"])
            self.assertEqual(actual, record["portable_sha256"], name)
            self.assertEqual(record["identical"], actual == record["reference_sha256"], name)
        adapter_parity = provenance["file_parity"]["rge_adapter/adapter.py"]
        self.assertTrue(adapter_parity["identical"])
        self.assertEqual(provenance["portable_files"]["rge_adapter/adapter.py"], adapter_parity["reference_sha256"])
        self.assertEqual(adapter_parity["reference_sha256"], provenance["references"]["reference_rge_adapter"]["sha256"])
        audit = backend.a15.update_source_audit()
        self.assertTrue(audit["ast_identical"])
        self.assertEqual(audit["update_ast_sha256"], provenance["body_ast"]["update"]["reference_sha256"])
        with patch.object(backend.a15.json, "loads", return_value={"body_ast": {"update": {"reference_sha256": "0"*64}}}):
            self.assertFalse(backend.a15.update_source_audit()["ast_identical"])


if __name__ == "__main__":
    unittest.main()
