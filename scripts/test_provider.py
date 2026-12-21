"""Run one recording locally or explicitly opt into a hosted request."""
import argparse
import sys
from pathlib import Path
from time import perf_counter

import av
from dotenv import load_dotenv

from shrutam_eval.providers.deepgram import Deepgram
from shrutam_eval.providers.faster_whisper_local import FasterWhisper
from shrutam_eval.providers.sarvam import Sarvam

PROVIDERS = {"faster_whisper_local": FasterWhisper, "sarvam": Sarvam, "deepgram": Deepgram}


def duration(path):
    with av.open(str(path)) as stream:
        if not stream.streams.audio:
            raise ValueError("No audio stream")
        seconds = sum(frame.samples / frame.sample_rate for frame in stream.decode(audio=0))
    if seconds <= 0:
        raise ValueError("Empty audio")
    return seconds


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--provider", required=True, choices=PROVIDERS)
    parser.add_argument("--language", required=True, help="kn, auto, en or multi by provider")
    parser.add_argument("--audio", required=True, type=Path)
    parser.add_argument("--allow-upload", action="store_true",
                        help="Authorize sending this recording to a potentially paid API")
    args = parser.parse_args(argv)
    provider = PROVIDERS[args.provider]()
    print(f"Provider: {args.provider}\nModel: {provider.model}")
    try:
        if not args.audio.is_file():
            raise ValueError("Expected a local audio file")
        seconds = duration(args.audio.resolve())
        print(f"Audio duration: {seconds:.3f} s")
        if isinstance(provider, FasterWhisper):
            provider.load()
        else:
            if not args.allow_upload:
                raise ValueError("Hosted calls require --allow-upload and may incur charges")
            if isinstance(provider, Sarvam) and seconds >= 30:
                raise ValueError("Use a clip under 30 seconds for Sarvam REST")
            load_dotenv(Path(__file__).resolve().parents[1] / ".env", interpolate=False)
        start = perf_counter()
        text = provider.transcribe(str(args.audio), args.language)
        elapsed = perf_counter() - start
        print(f"Processing time: {elapsed:.3f} s\nReal-time factor: {elapsed / seconds:.4f}")
        print(f"Raw transcription: {text}")
        return 0
    except Exception as exc:
        print(f"Error ({type(exc).__name__}): {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
