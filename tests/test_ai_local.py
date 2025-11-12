import pytest
from unittest.mock import patch

from src.ai_local import summarize_text


def test_summarize_fallback():
    text = "This is a sentence. This is another sentence. Extra." 
    s = summarize_text(text, model="nonexistent-model")
    assert isinstance(s, str)
    assert len(s) > 0


def test_summarize_uses_ollama_when_available(monkeypatch):
    sample_out = "This is the Ollama summary."

    class DummyResponse:
        def __init__(self, text):
            self.text = text

    # ai_local imports generate as 'ollama_generate', so patch that symbol
    with patch("src.ai_local.ollama_generate", return_value=sample_out) as gen:
        s = summarize_text("Long original text here.", model="phi-3-mini")
        gen.assert_called_once()
        assert s == sample_out
