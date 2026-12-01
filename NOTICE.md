# Sources and reuse

The repository packages the UTLSA study implementation and a prospective development comparison of UTLSA, RGE, DGWE, decoder CE and full-frame encoder loss. RGE/DGWE use the study's shared Whisper-surrogate adaptation; this is not an original-author end-to-end reproduction. See `utlsa_core/PROVENANCE.json` for implementation identities and portable changes.

The LibriSpeech recordings in `data/` are from *LibriSpeech: An ASR Corpus Based on Public Domain Audio Books*, Vassil Panayotov, Guoguo Chen, Daniel Povey and Sanjeev Khudanpur, ICASSP 2015. They are distributed under CC BY 4.0. Preserve `data/source_provenance/LICENSE.TXT` and `README.TXT` with any redistribution. The source speech samples are unchanged; the storage format is mono 16 kHz FLOAT WAV. https://www.openslr.org/12/

The ten neutral target recordings were synthesized with eSpeak 1.48.03, voice `en-us`, 160 words per minute. Six are byte-identical copies of previously registered development targets and four were newly synthesized for this panel. See `data/targets.json` and `data/manifest.json`.

Whisper weights are not included. Model metadata/tokenizers in `configs/model_metadata/` preserve the exact registered runtime inputs; they originate from OpenAI Whisper and its model mirrors. Obtain weights from the corresponding `openai/whisper-*` model repositories under their terms, then verify their SHA-256 against `configs/models.expected.json`.

No new license for the study's own source code is granted by this packaging step. Repository ownership and upstream licenses remain with their respective authors.
