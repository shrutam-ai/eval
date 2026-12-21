from .base import SpeechToText


class FasterWhisper(SpeechToText):
    def transcribe(self, audio_path: str, language: str) -> str:
        raise NotImplementedError
