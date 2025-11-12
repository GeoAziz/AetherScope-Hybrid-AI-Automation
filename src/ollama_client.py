"""Ollama HTTP client wrapper.

This module provides a small, robust client for talking to a local Ollama server.
It performs retries, timeouts, and best-effort response parsing.
"""
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import Optional, cast
from . import config


def _session_with_retries(total_retries: int = 3, backoff_factor: float = 0.3) -> requests.Session:
    s = requests.Session()
    retries = Retry(total=total_retries, backoff_factor=cast(int, backoff_factor), status_forcelist=[429, 500, 502, 503, 504])
    adapter = HTTPAdapter(max_retries=retries)
    s.mount("http://", adapter)
    s.mount("https://", adapter)
    return s


def generate(prompt: str, model: Optional[str] = None, max_tokens: int = 256, timeout: int = 10) -> str:
    """Generate text using local Ollama server.

    - prompt: the prompt to send
    - model: model name (falls back to env var OLLAMA_MODEL or 'phi-3-mini')
    - max_tokens: max tokens / length hint
    - timeout: request timeout in seconds

    Returns generated text (string). Raises RuntimeError on hard failures.
    """
    base_url = config.OLLAMA_URL.rstrip("/")
    model = model or getattr(config, "OLLAMA_MODEL", None) or "phi-3-mini"
    url = f"{base_url}/api/generate"

    payload = {
        "model": model,
        "prompt": prompt,
        "max_tokens": max_tokens,
    }

    session = _session_with_retries()
    try:
        resp = session.post(url, json=payload, timeout=timeout)
    except Exception as e:
        raise RuntimeError(f"Failed to connect to Ollama at {base_url}: {e}")

    if not resp.ok:
        raise RuntimeError(f"Ollama returned status {resp.status_code}: {resp.text}")

    # Try best-effort parsing for likely response shapes
    try:
        data = resp.json()
    except Exception:
        # If not JSON, return raw text
        return resp.text.strip()

    # Common shapes: {"text": "..."} or {"choices": [{"text": "..."}]} or {"generated_text": "..."}
    if isinstance(data, dict):
        if "text" in data and isinstance(data["text"], str):
            return data["text"].strip()
        if "generated_text" in data and isinstance(data["generated_text"], str):
            return data["generated_text"].strip()
        if "choices" in data and isinstance(data["choices"], list) and data["choices"]:
            first = data["choices"][0]
            if isinstance(first, dict) and "text" in first:
                return first.get("text", "").strip()

    # Fallback: if list of dicts
    if isinstance(data, list) and data:
        first = data[0]
        if isinstance(first, dict) and "generated_text" in first:
            return first.get("generated_text", "").strip()

    # As last resort, stringify JSON
    import json as _json

    return _json.dumps(data)
