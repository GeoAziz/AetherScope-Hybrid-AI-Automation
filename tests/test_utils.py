from src.utils import dedupe_topics

def test_dedupe_simple():
    items = [
        {"title": "Topic One"},
        {"title": "topic one"},
        {"title": "Topic Two"},
        {"topic": ""},
    ]
    out = dedupe_topics(items)
    assert len(out) == 2
    assert out[0]["title"] == "Topic One"
