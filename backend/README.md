# Annapurna Backend (Local Foundation)

Minimal FastAPI + PostgreSQL + SQLAlchemy + Alembic backend foundation for **Annapurna Farm Fresh & Organics**.

> **Scope note:** This is local development infrastructure only (not production-ready). It does not yet implement domain tables, authentication, checkout, or ecommerce business logic, and it leaves the existing React/Vite `localStorage` frontend demo untouched.

## Supported Python Version

- Python `>=3.11,<3.14` (verified on Python `3.12.8`).

## Local Setup

All commands below assume your working directory is `backend/`:

```powershell
cd backend
```

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -e ".[dev]"
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and update `DATABASE_URL` with your local PostgreSQL credentials:

```powershell
Copy-Item .env.example .env
```

Environment variables:

| Variable | Default | Description |
|---|---|---|
| `APP_ENV` | `development` | `development`, `test`, `staging`, or `production` |
| `APP_DEBUG` | `false` | FastAPI debug flag (must be `false` in `staging`/`production`) |
| `APP_NAME` | `Annapurna API` | OpenAPI application title |
| `LOG_LEVEL` | `INFO` | Python logging level |
| `DATABASE_URL` | `None` | PostgreSQL SQLAlchemy URL (`postgresql+psycopg://...`). Required in `staging`/`production`. |
| `CORS_ALLOWED_ORIGINS` | `http://localhost:5173` | Comma-separated allowed frontend origins |

### 4. Run database migrations (when PostgreSQL is running)

Ensure your local PostgreSQL database exists and `DATABASE_URL` is set in `.env`, then run:

```bash
alembic upgrade head
```

Note: Revision `20261204_0001` (`initial_baseline`) is an intentionally empty baseline migration with no application tables yet.

### 5. Start the API server

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Health Endpoint (`GET /health`)

The `GET /health` endpoint distinguishes **process liveness** from **database readiness**:

```json
{
  "status": "ok",
  "service": "annapurna-api",
  "environment": "development",
  "database": "ready"
}
```

- `status`: `"ok"` indicates the FastAPI process is running and serving HTTP requests.
- `database`:
  - `"ready"` — PostgreSQL responded to `SELECT 1`.
  - `"not_configured"` — `DATABASE_URL` is not set (allowed in local `development`/`test` mode).
  - `"unavailable"` — `DATABASE_URL` is set, but PostgreSQL could not be reached.

No database URLs, credentials, or exception stack traces are exposed in `/health` responses.

## Running Backend Tests

```bash
pytest
```
