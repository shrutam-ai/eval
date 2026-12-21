from ._http import credential, post, transcript
from .base import SpeechToText


class Deepgram(SpeechToText):
    model = "nova-3"

    def transcribe(self, audio_path: str, language: str) -> str:
        if language not in ("kn", "en", "multi"):
            raise ValueError("Expected kn, en or multi for code-switching")
        key = credential("DEEPGRAM_API_KEY")
        with open(audio_path, "rb") as audio:
            result = post(
                "https://api.deepgram.com/v1/listen",
                headers={"Authorization": f"Token {key}",
                         "Content-Type": "application/octet-stream"},
                params={"model": self.model, "language": language},
                data=audio,
            )
        return transcript(result, "results", "channels", 0, "alternatives", 0, "transcript")
