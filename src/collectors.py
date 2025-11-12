"""Pluggable collectors for trending topics (MVP).

Each function returns a list of dicts with at least: {title, url, source, date}
If API keys are not provided, the functions return sample fallback data so the orchestrator can run.
"""
from typing import List, Dict, Optional
from datetime import datetime
from . import config

def _sample_topics(source: str):
    now = datetime.utcnow().isoformat() + "Z"
    return [
        {"title": f"Sample trending from {source} #1", "url": "", "source": source, "date": now},
        {"title": f"Sample trending from {source} #2", "url": "", "source": source, "date": now},
    ]

def fetch_reddit_trending(limit: int = 10) -> List[Dict]:
    """Fetch trending topics from Reddit using PRAW if configured, otherwise return sample data."""
    try:
        if not (config.REDDIT_CLIENT_ID and config.REDDIT_CLIENT_SECRET):
            return _sample_topics("reddit")
        import importlib
        praw = importlib.import_module("praw")

        reddit = praw.Reddit(
            client_id=config.REDDIT_CLIENT_ID,
            client_secret=config.REDDIT_CLIENT_SECRET,
            user_agent=config.REDDIT_USER_AGENT,
        )
        subs = ["all", "popular"]
        topics = []
        for sub in subs:
            for s in reddit.subreddit(sub).hot(limit=limit):
                topics.append({
                    "title": s.title,
                    "url": s.url,
                    "source": "reddit",
                    "date": datetime.utcfromtimestamp(s.created_utc).isoformat() + "Z",
                })
        return topics
    except Exception:
        return _sample_topics("reddit")

def fetch_newsapi_trending(limit: int = 10) -> List[Dict]:
    """Fetch trending headlines from NewsAPI if configured; else sample."""
    try:
        if not config.NEWSAPI_KEY:
            return _sample_topics("newsapi")
        import importlib
        newsapi = importlib.import_module("newsapi")
        NewsApiClient = getattr(newsapi, "NewsApiClient")

        client = NewsApiClient(api_key=config.NEWSAPI_KEY)
        resp = client.get_top_headlines(language="en", page_size=limit)
        articles = resp.get("articles", [])
        topics = []
        for a in articles:
            topics.append({
                "title": a.get("title"),
                "url": a.get("url"),
                "source": "newsapi",
                "date": a.get("publishedAt"),
            })
        return topics
    except Exception:
        return _sample_topics("newsapi")

def fetch_google_trends(keywords: Optional[List[str]] = None) -> List[Dict]:
    """Fetch interest_over_time for keywords using pytrends. If no keywords provided, return some examples."""
    try:
        import importlib
        pytrends_mod = importlib.import_module("pytrends.request")
        TrendReq = getattr(pytrends_mod, "TrendReq")

        pytrends = TrendReq()
        if not keywords:
            keywords = ["ai", "chatgpt", "meme"]
        pytrends.build_payload(keywords, timeframe="now 7-d")
        df = pytrends.interest_over_time()
        # For MVP, convert recent spikes into topics
        topics = []
        if df is None or df.empty:
            return _sample_topics("google_trends")
        ts = df.index[-1].isoformat() + "Z"
        for k in keywords:
            topics.append({"title": f"{k} trending on Google", "url": "", "source": "google_trends", "date": ts})
        return topics
    except Exception:
        return _sample_topics("google_trends")
