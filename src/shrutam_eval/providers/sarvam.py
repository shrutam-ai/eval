from pathlib import Path

from ._http import credential, post, transcript
from .base import SpeechToText


class Sarvam(SpeechToText):
    model = "saaras:v4"

    def transcribe(self, audio_path: str, language: str) -> str:
        if language not in ("kn", "kn-IN", "auto"):
            raise ValueError("Expected kn, kn-IN or auto")
        fields = {"model": self.model, "mode": "codemix"}
        if language != "auto":
            fields["language_code"] = "kn-IN"
        key = credential("SARVAM_API_KEY")
        with open(audio_path, "rb") as audio:
            result = post(
                "https://api.sarvam.ai/speech-to-text",
                headers={"api-subscription-key": key},
                files={"file": ("audio" + Path(audio_path).suffix, audio)},
                data=fields,
            )
        return transcript(result, "transcript")
