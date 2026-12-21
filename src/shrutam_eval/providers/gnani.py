from .base import SpeechToText


class Gnani(SpeechToText):
    def transcribe(self, audio_path: str, language: str) -> str:
        raise NotImplementedError
