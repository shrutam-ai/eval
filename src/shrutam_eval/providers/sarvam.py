from .base import SpeechToText


class Sarvam(SpeechToText):
    def transcribe(self, audio_path: str, language: str) -> str:
        raise NotImplementedError
