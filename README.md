# Shrutam Eval

Benchmarking speech-to-text accuracy on Indian-language phone calls: word and character error rates, plus accuracy on amounts, dates, names and numbers.

## Setup

Use Python 3.11 and uv. From the repository root, create a virtual environment
and install the package in editable mode.

```sh
uv venv --python python3.11
uv pip install -e .
source .venv/bin/activate
```

For local credentials, manually copy .env.example to .env and fill in the
required values privately. Run `python scripts/check_keys.py` to check which
entries are set. The base installation skips PyTorch and speech models.

## Usage

```sh
shrutam-eval run --help
shrutam-eval run --providers sarvam deepgram --dataset calls-v0
```

Benchmarking is currently a placeholder. The CLI parses arguments and prints
a message. It makes no provider requests and reads no recordings.

## Data policy

No audio, transcripts or personal data are stored in this repository.

Keep datasets local as described in [the data guide](data/README.md).
Keep model files in models/ and benchmark output in results/.

## Single-recording checks

From the repository root, use the activated Python 3.11 environment above.
Run `python -m pytest -q` for offline tests. The manual script accepts one local
audio file without a dataset manifest or answer key. It prints the raw transcript
to the terminal. Avoid shared logs and terminal recordings.

### Faster Whisper

On Linux with an NVIDIA driver, install the CUDA 12 libraries in the virtual
environment. Set the library search path in each new shell before starting Python.

```sh
uv pip install -e '.[local]'
export LD_LIBRARY_PATH="$(find "$VIRTUAL_ENV/lib/python3.11/site-packages/nvidia" -type d -name lib | paste -sd:):/run/opengl-driver/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
python scripts/check_whisper_gpu.py
```

The probe checks CTranslate2 compute types and initializes cuBLAS and cuDNN.
It does not test model fit. See the [GPU requirements](https://github.com/SYSTRAN/faster-whisper#gpu).

Only after approving the weight download, populate the local cache once.

```sh
python -c 'from faster_whisper.utils import download_model; download_model("large-v3", cache_dir="models")'
```

```sh
audio=data/calls-v0/audio/call_001.wav
python scripts/test_provider.py --provider faster_whisper_local --audio "$audio" --language kn
python scripts/test_provider.py --provider faster_whisper_local --audio "$audio" --language auto
```

The provider uses cached large-v3 weights, CUDA and int8_float16. It requests
transcription and joins raw segment text. Use kn to guide decoding toward
Kannada or auto for language detection. Neither guarantees correct script
selection at every language switch. Reuse one provider instance across files
to retain the model. Missing weights or unusable CUDA cause an error.

### Hosted transcription

Only run these commands with permission to share the recording and incur API
charges. Each command uploads the whole file to the named service. The script
reads credentials from the environment or the project-local .env after opt-in.
Direct provider calls require exported credentials and send immediately.
No automatic retries occur.

```sh
audio=data/calls-v0/audio/call_001.wav
python scripts/test_provider.py --provider sarvam --audio "$audio" --language kn --allow-upload
python scripts/test_provider.py --provider deepgram --audio "$audio" --language multi --allow-upload
```

- [Sarvam REST](https://docs.sarvam.ai/api-reference-docs/speech-to-text/transcribe)
  uses SARVAM_API_KEY and saaras:v4 codemix. Use kn for kn-IN or auto for
  detection. English words stay in Latin script and Kannada in native script.
  The script limits this synchronous path to clips under 30 seconds.
- [Deepgram Nova-3](https://developers.deepgram.com/docs/models-languages-overview)
  uses DEEPGRAM_API_KEY. Choose [multi](https://developers.deepgram.com/docs/multilingual-code-switching)
  for Kannada-English switching. kn and en select monolingual recognition.
  Multilingual detection can also select other supported languages.

Processing time covers the transcription call through complete decoding,
including network time for hosted providers. It excludes the duration scan and
local model initialization. Real-time factor equals processing seconds divided
by audio seconds. These checks do not score accuracy.

### IndicConformer status

The gated [AI4Bharat 600M model](https://huggingface.co/ai4bharat/indic-conformer-600m-multilingual)
lists MIT licensing and Kannada (kn). It does not document Kannada-English
code-switching or a minimum GPU memory budget. Leave this provider disabled
pending access approval and review of the custom model code. Use a separate
Python environment for matching torch/torchaudio, transformers and the model
card's ONNX stack (1.20.1). CPU and GPU ONNX Runtime distributions share an
import namespace. Validate the GPU runtime separately before testing memory
use on the 6 GB device.
