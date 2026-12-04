# Backend Architecture

FastAPI routers handle HTTP/auth/schema; domain services enforce rules; SQLAlchemy persists; Pydantic schemas define API; Alembic evolves schema. Proposed modules: `api/v1`, `core`, `db`, `models`, `schemas`, `repositories`, `services`, `integrations`.

## Integrity rules

Checkout atomically checks/reserves stock, snapshots item prices and creates the order. Use row locks or conditional updates to prevent overselling. Provider calls occur outside long DB locks. Webhooks verify signatures, deduplicate event IDs and enforce state transitions. Money uses integer minor units or explicit PostgreSQL NUMERIC, never binary float. Currency likely INR but must be confirmed.

Use request-scoped DB sessions, versioned `/api/v1`, UTC ISO timestamps, stable errors and paginated lists. Admin routes require server-side authorization. Keep provider calls behind adapters. Background work must be durable if required; in-process tasks can be lost on restart. Add structured redacted logs, request IDs, health checks, backup monitoring and payment reconciliation. Satwik owns schema/migrations; see ownership files.

## Module responsibilities and file names

Proposed mapping (coordinate exact ownership before files are created): `app/api/v1/endpoints/auth.py` handles identity HTTP calls; `catalogue.py`, `cart.py`, `addresses.py`, `serviceability.py`, `orders.py`, `payments.py` expose feature routes; `admin.py` or `admin_*.py` applies admin router dependencies. `app/schemas/` contains request/response DTOs. `app/services/` enforces rules; transaction-critical `checkout.py`, `inventory.py`, `payments.py` are Satwik-owned/reviewed. `app/integrations/payments/<provider>.py`, `otp/<provider>.py` implement vendor adapters. See Santosh and Satwik role files for ownership boundaries.

## Request lifecycle

1. Middleware assigns/propagates request ID, validates host/security settings and records latency.
2. Router validates path/query/body via Pydantic; authentication dependency resolves actor.
3. Authorization checks role and resource ownership.
4. Service loads authoritative state and applies domain invariants.
5. Transaction commits or rolls back; exceptions map to safe stable error codes.
6. Response schema allowlists exposed fields; logs include outcome and request ID, not secrets.

Avoid hidden commits in repositories. Service transaction boundary should be obvious. For multi-step checkout, acquire locks in consistent order and keep transaction short. Use a unique constraint/idempotency record to defend against concurrent duplicate submissions, not only an in-memory check.

## Order/payment state machine

Represent valid transitions centrally, e.g. `pending_payment -> confirmed` only after verified payment; COD may enter confirmed only after order acceptance; `confirmed -> packing -> ready_for_dispatch -> out_for_delivery -> delivered`. Cancellation/refunds require explicit policy and inventory/payment side effects. This is a proposed illustration, not approved statuses. Store each transition event with actor, timestamp, reason and request ID. Reject illegal or stale transitions with 409. Webhooks may arrive late, duplicated or out of order; event deduplication and reconciliation are mandatory.

## Authentication/session decision

Choose token vs server-side session before frontend integration. If cookie sessions: HttpOnly, Secure, SameSite, CSRF tokens for state-changing requests, rotation and revocation. If bearer tokens: avoid localStorage for long-lived credentials, define refresh rotation and XSS exposure mitigation. Never invent “single device” as a UI-only feature; enforce sessions server-side if selected. Keep admin and customer authorization scopes explicit.

## Environment settings (names are proposals)

`APP_ENV`, `APP_DEBUG`, `PUBLIC_BASE_URL`, `DATABASE_URL`, `AUTH_SIGNING_KEY` or session secret, `CORS_ALLOWED_ORIGINS`, `LOG_LEVEL`, provider credentials, webhook secrets, `BACKUP_*` and `RATE_LIMIT_*`. Store actual values in deployment secret storage or protected environment. `.env.example` contains dummy values only. Production startup fails closed if required secret is absent or weak.

## Failure and recovery

Classify expected errors (validation, not found, forbidden, conflict, throttled) separately from unexpected 5xx. Retry only safe/idempotent provider/database operations. Health endpoints should distinguish liveness from readiness and avoid exposing dependency credentials. Database outage returns a safe service error; no checkout should be “accepted” without durable order state. Payment timeout leaves a reconcilable pending record. Periodic reconciliation compares local pending/settled rows against provider statement/API and surfaces mismatches for operator action.

## Release checklist

Review OpenAPI diff; migrate staging; verify environment configuration; run backup; apply migration once; start compatible application version; smoke-check health/catalogue/auth/checkout test path; inspect logs/metrics; verify webhook reachability; verify rollback/forward-fix plan. Do not run schema migration independently on every app worker.
