import wave
from unittest.mock import Mock

import pytest

from scripts import test_provider as smoke


@pytest.fixture
def clip(tmp_path):
    path = tmp_path / "silence.wav"
    with wave.open(str(path), "wb") as out:
        out.setparams((1, 2, 8000, 0, "NONE", ""))
        out.writeframes(bytes(32000))
    return ["--audio", str(path), "--language", "kn", "--provider"]


@pytest.mark.parametrize("name", ["sarvam", "deepgram"])
def test_no_upload_by_default(clip, name, monkeypatch, capsys):
    load = Mock()
    monkeypatch.setattr(smoke, "load_dotenv", load)
    monkeypatch.setattr(smoke.PROVIDERS[name], "transcribe", Mock())
    assert smoke.main(clip + [name]) == 1
    assert "--allow-upload" in capsys.readouterr().err
    load.assert_not_called()
    smoke.PROVIDERS[name].transcribe.assert_not_called()


def test_local_timing(clip, monkeypatch, capsys):
    monkeypatch.setattr(smoke.FasterWhisper, "load", Mock())
    monkeypatch.setattr(smoke.FasterWhisper, "transcribe", Mock(return_value=""))
    monkeypatch.setattr(smoke, "perf_counter", Mock(side_effect=[1, 2]))
    assert smoke.main(clip + ["faster_whisper_local"]) == 0
    output = capsys.readouterr().out
    assert "Audio duration: 2.000 s" in output
    assert "Real-time factor: 0.5000" in output
