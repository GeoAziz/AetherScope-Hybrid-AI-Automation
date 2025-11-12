# Notebooks

This folder contains Jupyter/Colab notebook stubs organized by purpose for the AetherScope project.

Structure

- `kaggle/` — historical and bulk dataset processing notebooks intended for Kaggle runs and exports.
- `colab/` — live / real-time data collection notebooks suitable for Google Colab (API keys, interactive runs).
- `local_processing/` — local model processing (Phi-3-mini via Ollama) and prompt-generation pipelines.

Quick usage

- Open any notebook in your environment (Jupyter, VS Code, or Colab).
- For Colab notebooks, copy to your Colab workspace and set required secrets (NewsAPI, Reddit, Google APIs) in Colab's environment or use `python-dotenv`.
- For local processing notebooks, ensure `OLLAMA_URL` and `OLLAMA_MODEL` are configured and Ollama is running.

Notes

- These stubs provide starter code and comments — extend them with real credentials, dataset IDs, and model calls as you wire the system together.
