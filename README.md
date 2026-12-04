## Repository structure and getting started

Annapurna Farm Fresh & Organics is a farm-to-table ecommerce project. This repository is a monorepo with the React/Vite app in frontend/, the FastAPI/PostgreSQL foundation in backend/, and agreements in docs/.

The customer storefront and admin prototype currently use browser-local demo state. The backend currently provides settings, database connectivity/session setup, an empty Alembic baseline, and GET /health. Ecommerce domain APIs, authentication, checkout and production integrations are not implemented yet.

## Quick start

### Frontend

Requirements: Node.js 20 (used by CI) and npm. Run from the repository root:

    cd frontend
    npm ci
    npm run dev

The dev server defaults to http://localhost:5173. Run npm run build for type-check and production build, or npm run preview to preview the built app. Check frontend/package.json for available scripts.

### Backend

Requirements: Python >=3.11,<3.14 (Python 3.12.8 verified) and PostgreSQL for database readiness. From the repository root, enter backend once:

    cd backend
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install --upgrade pip
    pip install -e ".[dev]"
    Copy-Item .env.example .env

Edit backend/.env locally and set DATABASE_URL to your PostgreSQL credentials. Never commit it. From the same backend working directory, run:

    alembic upgrade head
    uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

The initial migration is intentionally empty. Check http://127.0.0.1:8000/health for process and database status. See backend/README.md for details.

### Frontend API mode

The frontend defaults to demo mode. Copy frontend/.env.example to frontend/.env.local for local overrides. API mode has a root health check and typed client boundary, but most business endpoints are not implemented. Catalogue, cart, order, auth and admin API calls will not work against the current backend foundation.

## Repository structure

    .github/workflows/frontend-ci.yml  Frontend install/build on PRs to main
    backend/
      app/api/                          FastAPI routers; currently health only
      app/core/                         Environment-backed settings
      app/db/                           SQLAlchemy base, engine and sessions
      app/main.py                       FastAPI application
      migrations/                      Alembic environment and revisions
      tests/                            Backend foundation tests
      .env.example                      Safe local config template
      alembic.ini, pyproject.toml, README.md
    docs/
      API contracts.md                  Shared frontend/backend API agreement
      database.md                       Proposed schema and open decisions
      team_parallel_workflow.md         Ownership and phase sequence
      ...                               Other project handover documents
    frontend/
      public/                           Static images, icons and public assets
      src/components/                   Admin, common, storefront and UI components
      src/config/                       Demo business, pricing and brand config
      src/data/                          Demo seed data
      src/lib/api/                      API client, types and adapters
      src/pages/                         Storefront and admin routes
      src/store/                         Demo state and local persistence
      src/types/                         Frontend domain types
      .env.example, package.json, vite.config.ts
    README.md
    SPEC.md                             Product/demo specification

This is an overview, not a complete inventory. Inspect directories for exact files.

## Current implementation status and decisions

- Frontend screens are not all connected to live APIs; demo mode remains the default.
- The initial database migration creates no ecommerce tables. docs/database.md contains proposals and open decisions.
- No payment, OTP, email/SMS, storage, monitoring or production hosting provider is selected here. Vendors mentioned in planning documents remain candidates until approved.
- Demo prices, product claims, delivery fees/slots, coupons, referral rewards, wallet rules and legal details are placeholders until confirmed.
- Do not assume production approval for any demo value or vendor example.

## Development and review

- Work on feature branches; do not commit directly to main.
- Open feature-sized PRs with outcome, ownership/files, contract/schema, exact verification results, decisions/gaps and rollout notes.
- Align API payloads with docs/API contracts.md and backend OpenAPI; align models/migrations with docs/database.md after decisions are approved.
- Never commit credentials, local .env files, database dumps or real customer/payment data.
- Run frontend commands from frontend/ and backend commands from backend/.
- Follow docs/team_parallel_workflow.md for current ownership and phase sequence.

## Business decisions before production

The project owner must confirm legal entity and FSSAI details, evidence for product claims, live prices and delivery rules, payment provider/refunds, authentication/OTP policy, wallet/referral economics, hosting, backups and operational ownership. Do not infer approval from demo content or vendor mentions.
