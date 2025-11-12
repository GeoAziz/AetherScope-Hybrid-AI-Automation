# AetherScope — Project Roadmap

This roadmap organizes the work required to take AetherScope from MVP to a production-ready hybrid AI automation platform for trending topics. It breaks the work into phases, milestones, and concrete tasks with estimates, owners, acceptance criteria, and follow-up items.

Summary timeline (high level)
- Phase 0 (Week 0) — Preparation & environment (we're here)
- Phase 1 (Weeks 1–3) — MVP stabilization: reliable collectors, Ollama integration, orchestrator hardening
- Phase 2 (Weeks 4–6) — Cloud model integration, dataset quality automation, and deduplication
- Phase 3 (Weeks 7–10) — Automation & deployment: Apify Actors, CI/CD, dataset publishing
- Phase 4 (Weeks 11–14) — Monitoring, dashboard, scaling, and documentation polish

Phases, milestones and tasks

PHASE 0 — PREPARATION (Week 0)
- Goals: Ensure repo structure, local dev environment, and key placeholders are in place.
- Milestones:
  - Requirements file added and virtualenv instructions in README (done)
  - Notebooks folder added (done)
  - Basic tests and CI scaffold added (notebooks CI)
- Tasks:
  1. Confirm dev environment and Python version (3.11 recommended). Owner: Team. ETA: 0.5d.
  2. Install Ollama locally and pull phi-3-mini (you are installing this). Owner: You. ETA: depends on environment.
  3. Add `.env.example` with variable names (REDDIT_CLIENT_ID, NEWSAPI_KEY, HUGGINGFACE_API_KEY, OLLAMA_URL, OLLAMA_MODEL). Owner: Repo maintainer. ETA: 0.5d.

PHASE 1 — MVP STABILIZATION (Weeks 1–3)
- Goals: Make local pipeline (collect -> summarize -> prompt -> store) robust and repeatable.
- Milestones:
  - Collectors: retry, cache, and sample fallback behavior tested.
  - Ollama: robust client, model selection, validation script, and unit tests (done).
  - Orchestrator: concurrency control, error handling, and logs.
- Tasks:
  1. Add `scripts/validate_ollama.py` that pings `OLLAMA_URL` and runs a test prompt; return machine-readable JSON; add CLI. Owner: Dev. ETA: 1d.
  2. Improve `run_mvp.py` to support config flags: `--dry-run`, `--limit`, `--no-cloud`. Add logging and exit codes. Owner: Dev. ETA: 2d.
  3. Add a local cache for collectors to avoid API rate limits (filesystem or sqlite). Owner: Dev. ETA: 2d.
  4. Unit tests: expand coverage for collectors and ai wrappers; add CI test stage (pytest). Owner: Dev. ETA: 1d.

Acceptance criteria (Phase 1):
- `python run_mvp.py --dry-run` completes end-to-end without errors using fallback data.
- `scripts/validate_ollama.py` returns 200/OK JSON when Ollama reachable.
- Unit tests pass locally (`pytest -q`).

PHASE 2 — CLOUD INTEGRATION & DATA QUALITY (Weeks 4–6)
- Goals: Integrate a cloud creative expansion model and implement dataset validation and deduplication.
- Milestones:
  - Wire HF inference calls for creative expansion with retries, batching, and backoff.
  - Implement semantic deduplication using embeddings + FAISS (or open-source alternative).
  - Add schema validation for produced dataset entries (JSON Schema or pydantic models).
- Tasks:
  1. Implement `src/ai_cloud_hf.py` with model config and robust HF inference usage (Owner: Dev. ETA: 2d).
  2. Add embeddings generation for each topic summary (owner: Dev; ETA: 2d). Choose provider: local (if available) or Hugging Face embeddings.
  3. Build FAISS-based dedupe module: index summaries, query neighbors, and remove near-duplicates with threshold tunable. Owner: Dev. ETA: 3d.
  4. Implement dataset validator using pydantic models to enforce required fields and types. Owner: Dev. ETA: 1.5d.
  5. Add end-to-end integration tests with small sample datasets. Owner: QA. ETA: 2d.

Acceptance criteria (Phase 2):
- Generated datasets pass schema validation.
- Deduplication reduces redundant topics on sample data (documented threshold and tests).
- Cloud creative expansion returns variants and the system handles API errors gracefully.

PHASE 3 — AUTOMATION & DEPLOYMENT (Weeks 7–10)
- Goals: Make system autonomously runnable and deployable via Apify actors, with dataset publication and scheduling.
- Milestones:
  - Production-ready Apify Actor(s) that run the pipeline and publish to Apify Datasets or S3/Kaggle.
  - CI/CD: GitHub Actions to run unit tests, notebook parse tests, lint, and optionally deploy on tag.
  - Add credentials management guide and secrets handling.
- Tasks:
  1. Convert `apify/actor.js` into a production actor using the Apify SDK, add param handling, and environment linkage. Owner: Dev. ETA: 3d.
  2. Implement Apify dataset upload or S3 upload helper in the actor. Owner: Dev. ETA: 2d.
  3. Add GitHub Actions workflow to run tests on push and deploy actor on release tag. Owner: DevOps. ETA: 2d.
  4. Add scheduling and retry strategies for the actor (exponential backoff). Owner: Dev. ETA: 2d.

Acceptance criteria (Phase 3):
- Actor runs on Apify and publishes datasets to configured storage.
- CI passes on PR and main branch; releases trigger deployment steps.

PHASE 4 — MONITORING, DASHBOARD & SCALE (Weeks 11–14)
- Goals: Provide visibility and scale the pipeline for sustained operations.
- Milestones:
  - Lightweight dashboard (FastAPI + static frontend) showing recent topics, trends, and dataset links.
  - Monitoring/alerting for job failures and API quota exhaustion (email/Slack/Webhook).
  - Performance tuning and cost estimates for cloud inference usage.
- Tasks:
  1. Implement `src/api` FastAPI app that reads recent datasets and exposes small UI. Owner: Dev. ETA: 4d.
  2. Add logging + Sentry integration for error reporting (Owner: Dev; ETA: 2d).
  3. Document operational playbook (how to restart actor, rotate keys, run manual backfills). Owner: PM/Dev. ETA: 3d.

Acceptance criteria (Phase 4):
- Dashboard shows latest dataset and each job’s status.
- Alerts trigger when jobs fail or quotas approach limits.

Cross-cutting concerns (throughout the project)
- Security & secrets: Never commit credentials. Use environment variables and Apify secret store. Document secrets rotation and least privileges.
- Testing & QA: Unit tests for logic, notebook parse tests, optional nbval runs for safe notebooks, integration tests with sample data.
- Data governance: Include a `dataset-metadata.json` for each dataset: source list, date range, AI models used, parameters, and checksum.
- Cost & throttling: Track HF usage and implement caching; add budget alerts for cloud costs.
- Extensibility: Keep collectors and AI backends pluggable via a `src/plugins` pattern and config.

Minimal deliverables per milestone (artifact list)
- Phase 1: `run_mvp.py` hardened, `src/ollama_client.py`, unit tests passing, `scripts/validate_ollama.py`.
- Phase 2: `src/ai_cloud_hf.py`, dedupe module (FAISS), schema validator (pydantic or JSON Schema), integration tests.
- Phase 3: Apify actor(s) ready to deploy, CI workflows, dataset publishing connector.
- Phase 4: FastAPI dashboard, monitoring & alerting, operational docs.

Project governance and roles
- Owner / PM: roadmap, priorities, release sign-off.
- Core Dev: collectors, AI integrations, orchestrator, testing.
- DevOps: CI/CD, Apify actor deployment, monitoring and secrets.
- QA: tests, dataset validation, sample dataset reviews.

Risks & mitigation
- API rate limits/costs: mitigated by caching, batching, and fallbacks. Add budget monitoring.
- Model variance/quality: mitigate with validation heuristics, human spot checks, and model ensemble if needed.
- Data privacy/legal: ensure usage is consistent with source TOS; scrub PII before publishing.

Metrics & success criteria
- Technical:
  - Pipeline success rate: >= 95% scheduled runs succeed without manual intervention.
  - Dataset quality: >= 95% of generated entries pass schema validation and automatic semantic checks.
- Business:
  - Time to usable dataset after run: < 5 minutes for MVP local pipeline on sample data.
  - Number of useful prompt variants produced per topic: configurable (default >= 3).

Roadmap next actions (what I'll do next for you)
1. Create `scripts/validate_ollama.py` to help you confirm the local Ollama installation is working. (ETA: 1 day)
2. Add `.env.example` to the repo and update README to reference it. (ETA: 0.5 day)
3. Implement HF cloud wrapper with a sample usage and add a small cost/usage note. (ETA: 2 days)

If this roadmap looks good, tell me which immediate action you'd like me to take and I'll start implementing it and track progress in the todo list.

---
Generated: by the AetherScope engineering bot — use this as the canonical plan and update ownership/ETAs as needed.
