from .base import SpeechToText


class FasterWhisper(SpeechToText):
    model = "large-v3"

    def __init__(self):
        self._engine = None

    def load(self):
        if self._engine is None:
            from faster_whisper import WhisperModel

            self._engine = WhisperModel(
                self.model, device="cuda", compute_type="int8_float16",
                download_root="models", local_files_only=True,
            )
        return self._engine

    def transcribe(self, audio_path: str, language: str) -> str:
        if language not in ("kn", "en", "auto"):
            raise ValueError("Expected kn, en or auto")
        segments, _ = self.load().transcribe(
            audio_path, language=None if language == "auto" else language,
            task="transcribe",
        )
        return "".join(segment.text for segment in segments)
