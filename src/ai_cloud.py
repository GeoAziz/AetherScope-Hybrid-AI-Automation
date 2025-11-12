"""Cloud AI wrappers for creative prompt expansion (MVP)

This contains a simple Hugging Face Inference API wrapper. If no API key is provided,
it will use a small heuristic expansion to keep the pipeline runnable.
"""
from typing import List
import requests
from . import config

def expand_prompt(base_prompt: str, model: str = "gpt2", max_new_tokens: int = 128) -> List[str]:
    """Return a list of creative prompt variants based on base_prompt.

    If HUGGINGFACE_API_KEY is present, call the inference API. Otherwise return heuristic expansions.
    """
    hf_key = config.HUGGINGFACE_API_KEY
    if hf_key:
        try:
            url = f"https://api-inference.huggingface.co/models/{model}"
            headers = {"Authorization": f"Bearer {hf_key}"}
            payload = {"inputs": base_prompt, "parameters": {"max_new_tokens": max_new_tokens}}
            resp = requests.post(url, headers=headers, json=payload, timeout=15)
            if resp.ok:
                out = resp.json()
                # Best-effort parsing depending on model response
                if isinstance(out, dict) and "generated_text" in out:
                    return [out["generated_text"].strip()]
                if isinstance(out, list) and out and isinstance(out[0], dict) and "generated_text" in out[0]:
                    return [o["generated_text"].strip() for o in out]
        except Exception:
            pass

    # Fallback: produce 3 light-weight variants
    variants = [
        base_prompt,
        base_prompt + "\n\nAdd 3 creative angles and short hooks.",
        base_prompt + "\n\nMake this prompt vivid and attention-grabbing for social media.",
    ]
    return variants
