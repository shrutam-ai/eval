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
