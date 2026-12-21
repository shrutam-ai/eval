from .base import SpeechToText


class IndicConformer(SpeechToText):
    def transcribe(self, audio_path: str, language: str) -> str:
        raise NotImplementedError
