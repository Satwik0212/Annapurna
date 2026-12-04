# Satwik Ownership and Working Agreement

## Role

Confirmed work split: Satwik handles backend and database work; Santosh handles frontend and backend work. Satwik leads persistence and database correctness. Santosh may implement assigned HTTP/API/application-service modules. The overlap is resolved feature by feature through explicit path ownership and shared contracts.

## Primary ownership

- PostgreSQL schema and constraints.
- SQLAlchemy Base, engine/session configuration, database migrations and migration review.
- ORM models and persistence/repository modules as they are added.
- Transaction-critical data integrity: checkout/order writes, stock reservation/capture/release, idempotency, payment/ledger state, concurrency, and safe retries.
- Database design sections of docs/database.md, coordinated with API owners.

Current foundation paths include backend/app/db/base.py, backend/app/db/session.py, backend/migrations/**, backend/alembic.ini, and backend/app/core/config.py. The initial migration is empty; future app/models or service paths listed in planning docs are proposals until created.

## Shared backend boundaries

Satwik does not automatically own every FastAPI route. Santosh can own HTTP routers, DTOs and application-service orchestration when assigned in a feature PR. Satwik owns persistence interfaces and critical transaction semantics. Agree imports/interfaces before implementation and list exact file ownership in each PR. No one changes the public API contract or DB model assumption silently.

## Must coordinate before changing

Coordinate product/variant/stock semantics, order states and transitions, money/currency, idempotency scope, auth/session, deletion/retention, payment event handling, migrations affecting route-owned modules, CORS/environment settings, and deployment configuration. Keep docs/API contracts.md, docs/database.md and OpenAPI aligned for accepted choices.

## Migration and review duties

- One migration author (Satwik) owns each revision; coordinate before generation if another branch is active.
- Never rewrite a migration already merged/shared. Add a forward migration.
- Inspect generated SQL for destructive changes; test a fresh database and upgrade from the prior revision.
- Prefer expand/migrate/contract for breaking production changes. Back up and rehearse restore before production migration.
- Document constraints, data changes, rollback or forward-fix, and exact verification in the PR.
- Keep test data synthetic and credentials out of docs/Git.

## Not assumed

This role does not decide business rules, provider choice, hosting, operational on-call, migration deployment approval, or production data retention. The project owner must approve those.
