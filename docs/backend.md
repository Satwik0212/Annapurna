# Backend Architecture and Current Foundation

## Implemented now

The backend in main is a small local foundation, not the planned ecommerce API. Verified files:

    backend/app/main.py                         FastAPI application factory/app
    backend/app/api/health.py                   GET /health router
    backend/app/core/config.py                  Typed environment settings
    backend/app/db/base.py                     SQLAlchemy declarative base
    backend/app/db/session.py                  Lazy engine, session dependency, DB readiness
    backend/alembic.ini                         Alembic configuration
    backend/migrations/env.py                  Settings/metadata integration
    backend/migrations/versions/20261204_0001_initial_baseline.py  Empty initial revision
    backend/tests/test_health_and_config.py    Foundation tests
    backend/pyproject.toml, backend/README.md

The route GET /health is at the root, not under /api/v1. The initial migration creates no domain tables. No auth, catalogue, cart, order, checkout, inventory, payment, or admin business APIs exist in this baseline. Frontend business adapters must not be described as server implementation.

## Target backend layering (proposal)

When features are approved, use FastAPI routers for HTTP, Pydantic request/response schemas, application/domain services for rules, persistence/repositories and SQLAlchemy for data, and Alembic for schema changes. Target packages might include api/v1, core, db, models, schemas, repositories, services and integrations; do not create empty modules just to match the diagram. Add files with an assigned feature and PR.

### Ownership

Satwik leads schema, ORM models, migrations, persistence interfaces and transaction-critical data integrity. Santosh owns frontend and may own explicitly assigned API routers/request-response mapping/application orchestration. Each PR lists its exact backend files and review dependencies. Shared OpenAPI/API changes are coordinated. See santosh.md and satwik.md.

## Request lifecycle (target)

1. Middleware assigns a request ID and applies approved request-size/security settings.
2. Router validates path/query/body using request schemas.
3. Authentication resolves the actor; authorization checks role and resource ownership.
4. Application service loads authoritative state and applies approved business rules.
5. A clear transaction boundary commits or rolls back persistence changes.
6. Response schema allowlists fields; logs contain request ID/outcome but not passwords, OTPs, tokens or secrets.

Repositories should not commit hidden transactions. For checkout, use a short transaction and consistent locking/conditional updates. Use database uniqueness/idempotency constraints for duplicate submissions; an in-memory check is insufficient.

## Integrity rules (target requirements)

- Server recalculates price, discounts, tax, delivery fees, stock, serviceability and permissions.
- Money uses integer minor units or fixed-precision PostgreSQL NUMERIC, never binary floating point. Currency remains to be approved.
- Order lines preserve price/product/address snapshots after confirmation.
- Inventory reservation/deduction semantics must be selected before checkout implementation.
- Payment calls occur outside long-held DB locks. Verify webhook signatures over raw bytes, deduplicate provider events, match amount/currency, enforce state transitions, and reconcile.
- Admin routes enforce authorization server-side; hiding a UI control is not access control.

## API and error behavior (target)

Proposed business API prefix is /api/v1. The root health endpoint remains /health unless a deliberate contract/code change is agreed. Use UTC ISO-8601 timestamps, bounded pagination, stable error codes and safe messages. Expected validation/not-found/forbidden/conflict/throttled errors are distinct; unexpected failures return safe 5xx without stack traces or secrets. See docs/API contracts.md for proposed payloads.

## Auth and sessions (open design)

Choose cookie session versus bearer token/refresh design before live integration. Cookie sessions require HttpOnly/Secure/SameSite settings and CSRF defense for state-changing requests. Bearer designs require rotation/revocation and XSS exposure mitigation; do not put long-lived credentials in localStorage. Define separate admin/customer authorization scopes. Exact identity method, OTP policy, and single-device semantics remain open.

## Settings and operations

Current settings are APP_ENV, APP_DEBUG, APP_NAME, LOG_LEVEL, DATABASE_URL and CORS_ALLOWED_ORIGINS as implemented in backend/app/core/config.py. Future auth/provider/rate-limit/backup settings are proposals; actual secrets belong in protected environment configuration, not Git. Production must fail closed when required secrets/configuration are missing or unsafe.

## Failures and release

A database outage must not result in a falsely accepted order. A provider timeout should leave a reconcilable pending record if payments are implemented. Retry only safe/idempotent work. Add durable background processing only when needed; process-local tasks can be lost on restart. Before launch, validate OpenAPI, migrate staging, verify backup/restore, run approved checkout smoke flow, inspect redacted logs and document forward-fix/rollback. Never run schema migration independently on every application worker.
