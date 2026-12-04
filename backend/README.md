# Annapurna Backend (Local Foundation)

Minimal FastAPI + PostgreSQL + SQLAlchemy + Alembic backend foundation for Annapurna Farm Fresh & Organics.

> Scope: local development infrastructure only; not production-ready. It provides configuration, database connectivity/session setup, an empty Alembic baseline, and GET /health. It does not yet implement domain tables, authentication, checkout, or ecommerce business APIs. The frontend demo continues to use browser-local storage.

## Supported Python version

Python >=3.11,<3.14 (verified on Python 3.12.8).

## Local setup

From the repository root, run cd backend once. All subsequent commands assume backend/ is the current working directory.

### 1. Create and activate a virtual environment

Windows PowerShell, starting from the repository root:

    cd backend
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1

macOS/Linux, starting from the repository root:

    cd backend
    python3 -m venv .venv
    source .venv/bin/activate

### 2. Install dependencies

From backend/:

    python -m pip install --upgrade pip
    pip install -e ".[dev]"

### 3. Configure environment variables

Copy the safe template and edit backend/.env locally:

    Copy-Item .env.example .env

Set DATABASE_URL to your local PostgreSQL database. Never commit backend/.env or share its password.

| Variable | Default | Description |
|---|---|---|
| APP_ENV | development | development, test, staging, or production |
| APP_DEBUG | false | FastAPI debug flag; must be false in staging/production |
| APP_NAME | Annapurna API | OpenAPI application title |
| LOG_LEVEL | INFO | Python logging level |
| DATABASE_URL | unset | PostgreSQL SQLAlchemy URL; required in staging/production |
| CORS_ALLOWED_ORIGINS | http://localhost:5173 | Comma-separated allowed frontend origins |

### 4. Run the database migration

Ensure PostgreSQL is running, the database exists, and DATABASE_URL is configured. From backend/:

    alembic upgrade head

Revision 20261204_0001 (initial_baseline) is intentionally empty; it creates no application tables. Add domain schema only through reviewed Alembic revisions.

### 5. Start the API server

From backend/:

    uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

Open http://127.0.0.1:8000/health. The health route is at the root path; the backend does not yet expose versioned business API endpoints.

## Health endpoint: GET /health

Example response:

    {
      "status": "ok",
      "service": "annapurna-api",
      "environment": "development",
      "database": "ready"
    }

- status=ok means the FastAPI process is responding.
- database=ready means PostgreSQL responded to SELECT 1.
- database=not_configured means DATABASE_URL is unset; allowed in local development/test.
- database=unavailable means a configured database could not be reached.

The response does not include database URLs, credentials, or exception traces.

## Tests

Install development dependencies, then from backend/ run:

    pytest
