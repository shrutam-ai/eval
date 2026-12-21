import sys
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
import requests

from shrutam_eval.providers.deepgram import Deepgram
from shrutam_eval.providers.faster_whisper_local import FasterWhisper
from shrutam_eval.providers.sarvam import Sarvam


def test_whisper(monkeypatch):
    factory = Mock()
    monkeypatch.setitem(sys.modules, "faster_whisper", SimpleNamespace(WhisperModel=factory))
    provider = FasterWhisper()
    factory.assert_not_called()
    engine = factory.return_value
    for language, expected in [("kn", "kn"), ("auto", None)]:
        engine.transcribe.return_value = (iter([SimpleNamespace(text=" A"),
                                               SimpleNamespace(text=" B")]), None)
        assert provider.transcribe("unused", language) == " A B"
        engine.transcribe.assert_called_with("unused", language=expected, task="transcribe")
    factory.assert_called_once_with("large-v3", device="cuda", compute_type="int8_float16",
                                    download_root="models", local_files_only=True)


@pytest.fixture
def http(monkeypatch, tmp_path):
    for name in ("SARVAM_API_KEY", "DEEPGRAM_API_KEY"):
        monkeypatch.setenv(name, "dummy")
    send = Mock()
    monkeypatch.setattr(requests, "post", send)
    send.return_value.status_code = 200
    path = tmp_path / "empty.wav"
    path.touch()
    return send, str(path)


def test_sarvam(http):
    send, path = http
    send.return_value.json.return_value = {"transcript": " raw "}
    assert Sarvam().transcribe(path, "kn") == " raw "
    assert send.call_args.kwargs["data"] == {
        "model": "saaras:v4", "mode": "codemix", "language_code": "kn-IN"
    }
    assert "file" in send.call_args.kwargs["files"]


@pytest.mark.parametrize("language", ["kn", "multi"])
def test_deepgram(http, language):
    send, path = http
    send.return_value.json.return_value = {
        "results": {"channels": [{"alternatives": [{"transcript": " raw "}]}]}
    }
    assert Deepgram().transcribe(path, language) == " raw "
    assert send.call_args.kwargs["params"] == {"model": "nova-3", "language": language}


@pytest.mark.parametrize("provider", [Deepgram, Sarvam])
@pytest.mark.parametrize("status, message", [(429, "Rate limited"), (403, "403"),
                                             (500, "500"), (200, "Missing transcript")])
def test_errors(http, provider, status, message):
    send, path = http
    send.return_value.status_code = status
    send.return_value.json.return_value = {}
    with pytest.raises(RuntimeError, match=message):
        provider().transcribe(path, "kn")
    assert send.call_count == 1
    assert send.call_args.kwargs["allow_redirects"] is False


@pytest.mark.parametrize("provider", [Deepgram, Sarvam])
def test_timeout(http, provider):
    send, path = http
    send.side_effect = requests.Timeout("private")
    with pytest.raises(RuntimeError, match="timed out$"):
        provider().transcribe(path, "kn")
