"""Local AI processing wrappers (MVP)

This module contains a small wrapper that will call an Ollama-like local server if available,
otherwise it falls back to a very small heuristic summarizer.
"""
from typing import Optional
from . import config
from .ollama_client import generate as ollama_generate


def summarize_text(text: str, model: Optional[str] = None, max_tokens: int = 256) -> str:
    """Summarize `text` using local Ollama if available, otherwise fallback.

    - model: optional model name; if None, uses env OLLAMA_MODEL or default 'phi-3-mini'.
    - Returns a short summary string.
    """
    prompt = f"Summarize the following text in 2-3 concise sentences:\n\n{text}"
    # Try Ollama
    try:
        out = ollama_generate(prompt, model=model, max_tokens=max_tokens)
        if out and isinstance(out, str) and out.strip():
            return out.strip()
    except Exception:
        # Fall through to heuristic
        pass

    # Fallback: naive first-2-sentences heuristic
    try:
        sentences = text.replace("\n", " ").split(".")
        if not sentences:
            return text[: min(200, len(text))]
        summary = ".".join(s.strip() for s in sentences[:2]).strip()
        if not summary.endswith("."):
            summary += "."
        return summary
    except Exception:
        return text[: min(200, len(text))]
