import pytest

from shrutam_eval.cli import main
from shrutam_eval.providers.base import SpeechToText
from shrutam_eval.providers.gnani import Gnani


def test_provider_placeholder():
    assert issubclass(Gnani, SpeechToText)
    with pytest.raises(NotImplementedError):
        Gnani().transcribe("unused.wav", "kn")


def test_run(monkeypatch, capsys):
    monkeypatch.setattr(
        "sys.argv",
        ["shrutam-eval", "run", "--providers", "sarvam", "deepgram", "--dataset", "calls-v0"],
    )
    main()
    assert "Benchmarking is not implemented yet." in capsys.readouterr().out
