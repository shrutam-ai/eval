import pytest

from shrutam_eval.cli import main
from shrutam_eval.providers.base import SpeechToText
from shrutam_eval.providers.sarvam import Sarvam


def test_provider_placeholder():
    assert issubclass(Sarvam, SpeechToText)
    with pytest.raises(NotImplementedError):
        Sarvam().transcribe("unused.wav", "kn")


def test_run(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["shrutam-eval", "run", "--providers", "sarvam", "deepgram", "--dataset", "calls-v0"],
    )
    main()
    assert "Benchmarking is not implemented yet." in capsys.readouterr().out
