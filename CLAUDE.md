# nightly

Mobile-first job-matching app for Indian students and freshers. Live: web https://nightlyjobs.vercel.app, API https://suharshit-nightly-api.hf.space.

## Where context lives

| File | Holds | When to use it |
| --- | --- | --- |
| [docs/plan.md](docs/plan.md) | Open tasks and known issues | Loaded below. Update it when a task is finished or found |
| [PROGRESS.md](PROGRESS.md) | Dated done / broken / next notes | Read the latest day before starting; append after work |
| [docs/decisions.md](docs/decisions.md) | What was decided and why | Read before changing design, search, extraction or the agent |
| [docs/research.md](docs/research.md) | Findings from probes, evals and users | Read for planning; add new findings with their source |
| [README.md](README.md) | What is built: features, architecture, eval tables | Update when behaviour changes |
| [docs/BRIEF.md](docs/BRIEF.md) | Original spec (25 Nov) | Background. Parts are outdated: the API is not on Docker, the email digest is not built |

Where BRIEF and the code differ, the code is right.

@docs/plan.md

## Hard constraints

- Budget is ₹0. Use free tiers only and never add a payment method.
- Open-weight models only: Groq free tier, with local Ollama as the fallback.
  - Agent: `openai/gpt-oss-120b`, with `qwen/qwen3.8-27b` as the agent-eval comparison.
  - Extraction and 429 fallback: `openai/gpt-oss-20b`.
  - The Llama 3.x models in the brief were shut down by Groq on 16 Aug 2026.
- Free limits per model (rate-limits docs, read 25 Nov 2026): 30 RPM, 1K RPD, 8K TPM, 200K TPD. Limits apply per organisation, so drive the limiter from the `x-ratelimit-*` headers.
- Data comes only from the public job-board APIs: Greenhouse, Lever and Ashby. No scraping of LinkedIn, Naukri or Indeed. Send 1 request/second with a User-Agent.
- No invented numbers. Every metric must come from a script or a log. Never create eval labels with an LLM; the owner labels.
- Ask before adding a paid service or a closed model, changing the stack, adding a dependency heavier than a few MB, or deleting data.
- Never commit `.env` or keys.

## Stack

- `web/`: Next.js 14 + Tailwind on Vercel
- `api/`: FastAPI + Pydantic v2 on a free Hugging Face ZeroGPU Gradio Space (Python 3.12, see `deploy/hf-space/`)
- `worker/`: ingest, extract and embed jobs, run by GitHub Actions cron at 02:00 IST (CI and ingest use Python 3.11)
- `db/migrations/`: Supabase Postgres with pgvector and tsvector
- Models: `BAAI/bge-small-en-v1.5` for embeddings and `cross-encoder/ms-marco-MiniLM-L-6-v2` for reranking, both on CPU

## Run commands

```sh
docker compose up -d db                    # local Postgres + pgvector, with migrations applied
.venv/Scripts/python -m pip install -r requirements-dev.txt
.venv/Scripts/python -m pytest
.venv/Scripts/python -m ruff check .
.venv/Scripts/python -m worker.ingest      # fetch all boards into DATABASE_URL (Supabase: live data)
.venv/Scripts/python -m worker.extract --backend rules
.venv/Scripts/python -m worker.extract --backend groq --limit 300
.venv/Scripts/python -m worker.embed
.venv/Scripts/python scripts/check_slugs.py
.venv/Scripts/python -m uvicorn api.app.main:app --reload --port 8000   # Supabase; scripts/run_api_local.py uses the Docker DB
npm --prefix web install
npm --prefix web run dev                   # http://localhost:3000
npm --prefix web run typecheck
.venv/Scripts/python -m eval.run_search_eval    # also: run_extract_eval, run_agent_eval
```

Two databases in `.env`: `DATABASE_URL` is Supabase (live data and the `eval` snapshot the labels belong to), so ingest, `scripts.migrate`, the evals and a local API all act on it. `DATABASE_URL_LOCAL` is the Docker Postgres; `pytest` always uses it (`tests/conftest.py`) and refuses a non-local URL. To run the API or a script on the local DB, set `DATABASE_URL` to the local URL in that shell first.

`docker-compose.yml` mounts migrations 001–004 only, so a local database lacks `005_bug_reports.sql` until it is applied.

## Deploys

A push to `main` goes live: Vercel deploys `web/`, and `deploy-api.yml` uploads the API to the Space when `api/`, `worker/`, `deploy/hf-space/` or the workflow itself change.

## Cut order (first to go → last)

1. Email digest, replaced by "New since yesterday"
2. Personalisation simulation eval
3. Ashby adapter
4. Chat UI polish
5. Personalisation
6. The agent

Never cut ingestion, hybrid search + rerank, the search eval table, a public URL or real users.

## Working rules

- Build thin vertical slices and boring code. No agent frameworks.
- Keep `pytest` green before every commit, and make small commits.
- Work on a branch and merge through a pull request.
- Push every night and update `PROGRESS.md` (done / broken / next).
- Local network note: the university network intercepts some HTTPS, so curl can fail with `SEC_E_UNTRUSTED_ROOT`. Python clients work.
