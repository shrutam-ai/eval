from abc import ABC, abstractmethod


class SpeechToText(ABC):
    @abstractmethod
    def transcribe(self, audio_path: str, language: str) -> str:
        raise NotImplementedError
