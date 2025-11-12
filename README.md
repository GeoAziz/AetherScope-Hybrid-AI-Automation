# AetherScope — Hybrid AI Automation Platform for Trending Topics (MVP)

This repository contains an MVP scaffold for AetherScope: an autonomous hybrid AI automation system for collecting trending topics, summarizing them locally, expanding prompts with cloud models, and storing structured datasets.

This MVP focuses on:
- Collecting trending topics from Reddit, NewsAPI, and Google Trends (pluggable connectors).
- Local summarization (Ollama / Phi-3-mini placeholder).
- Cloud prompt expansion via Hugging Face (placeholder using HF Inference API).
- Storing outputs as JSON and CSV.
- Apify Actor template to schedule/trigger the workflow (template).

Quickstart (MVP):

1. Create and activate a Python virtualenv (optional but recommended).

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Set environment variables for any connectors you want to enable (optional — the scripts include fallbacks):

- `REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`, `REDDIT_USER_AGENT` for Reddit (PRAW)
- `NEWSAPI_KEY` for NewsAPI
- None required for Google Trends (pytrends)
- `HUGGINGFACE_API_KEY` for Hugging Face inference if you want to use cloud expansion
- `OLLAMA_URL` (optional) for local Ollama server, default: `http://localhost:11434`

4. Run the MVP orchestrator (uses env keys if present, otherwise sample fallback):

```bash
python run_mvp.py
```

Output: a `datasets/` folder containing JSON and CSV files with topics, summaries, prompts, and metadata.

Next steps and roadmap:
- Wire full Ollama Phi-3-mini calls and HF model endpoints (Gemma/Mistral) once API access is set up.

Ollama (local model) notes
--------------------------

This project includes a robust local Ollama client at `src/ollama_client.py` and `src/ai_local.py` is wired to use it.

Install Ollama locally (official instructions):

1. Follow the Ollama install docs for your platform: https://ollama.com/docs
2. Start Ollama with the desired model, e.g.:

```bash
# example: pull and run phi-3-mini if available on Ollama
ollama pull phi-3-mini
ollama run phi-3-mini
```

3. Configure `OLLAMA_URL` in your environment if your Ollama server is not at the default `http://localhost:11434`.

Environment variables you can set:

- `OLLAMA_URL` - base URL for the Ollama HTTP server (default `http://localhost:11434`)
- `OLLAMA_MODEL` - default model name used by `ai_local` if not provided explicitly

The client performs retries and will fall back to a heuristic summarizer if Ollama is unreachable or returns unexpected responses.
- Implement duplicate detection using semantic hashing / embeddings.
- Add Apify actor deployment steps and CI/CD scaffolding.
- Add FastAPI dashboard for live visualization.

Notebooks
---------

We provide a set of notebooks for historical data processing (Kaggle), live/interactive collection (Colab), and local model processing.

- `notebooks/kaggle/` — historical dataset cleaning and export (CSV/JSONL) for Kaggle.
- `notebooks/colab/` — interactive Colab-ready notebooks for live fetches (Google Trends, Reddit, NewsAPI) and CSV export.
- `notebooks/local_processing/` — examples for local summarization with Ollama and prompt-generation pipelines.

One-line run instructions
------------------------

Open a notebook in Jupyter/VS Code or Colab. Example (local):

```bash
# run the local summarization notebook with nbconvert (execute in-place)
jupyter nbconvert --to notebook --execute notebooks/local_processing/01_summarization_pipeline.ipynb --inplace
```

For CI / quick validation we also include a lightweight GitHub Actions workflow that validates notebooks are parseable.

License: MIT
