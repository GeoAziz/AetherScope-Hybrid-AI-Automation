"""Utility helpers for AetherScope"""
from typing import List, Dict, Any

def dedupe_topics(topics: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Simple dedupe by normalized title. Keeps first occurrence."""
    seen = set()
    out = []
    for t in topics:
        key = (t.get("title") or t.get("topic") or "").strip().lower()
        if not key:
            continue
        if key in seen:
            continue
        seen.add(key)
        out.append(t)
    return out
