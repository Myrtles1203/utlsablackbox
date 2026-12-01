"""Portable LibriSpeech100 algorithm core.

The package does not select a historical model cache.  Set
``UTLSA_MODEL_CONFIG`` to a JSON path map before model/tokenizer use; CPU
algorithm and adapter tests can import it with an empty ``MODELS`` map.
"""

__all__ = ["backend", "loss_backend"]
