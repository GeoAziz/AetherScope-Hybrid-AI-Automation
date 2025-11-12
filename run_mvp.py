"""MVP orchestration script for AetherScope.

This script ties collectors, local summarization, cloud expansion, dedupe, and storage together.
"""
from src import collectors, ai_local, ai_cloud, store, utils
from src import config
from datetime import datetime
import os

def run_once():
    print("AetherScope MVP run starting...")
    # Collect
    r = collectors.fetch_reddit_trending()
    n = collectors.fetch_newsapi_trending()
    g = collectors.fetch_google_trends()
    all_topics = r + n + g

    # Normalize into items with summary and prompts
    enriched = []
    for t in all_topics:
        title = t.get("title") or t.get("topic") or ""
        text = title
        summary = ai_local.summarize_text(text)
        base_prompt = f"Write 3 short prompts for content creation based on this topic: {summary}"
        creative = ai_cloud.expand_prompt(base_prompt)
        item = {
            "topic": title,
            "summary": summary,
            "base_prompt": base_prompt,
            "creative_prompts": creative,
            "source": t.get("source"),
            "date": t.get("date") or datetime.utcnow().isoformat() + "Z",
        }
        enriched.append(item)

    # Quality: dedupe
    deduped = utils.dedupe_topics(enriched)

    # Save
    path = store.save_dataset(deduped, filename_prefix="aetherscope-mvp")
    print(f"Saved dataset JSON to: {path}")
    print("Done.")

if __name__ == "__main__":
    run_once()
