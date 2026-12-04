# Santosh Ownership and Working Agreement

## Role

Confirmed work split: Santosh handles frontend and backend implementation; Satwik handles backend and database work. Their backend responsibilities overlap at the API/service-to-persistence boundary, so each feature PR must list exact paths and interfaces. This is a working agreement for the current repository, not a claim that every planned module exists.

## Primary ownership

### Frontend

Santosh owns frontend/**: React/Vite application, storefront and admin screens, components, frontend configuration, API client/adapters, client-side display validation, loading/empty/error/retry states, responsiveness, and accessibility. The current API boundary is under frontend/src/lib/api/; the app remains demo-mode by default and is not fully connected to live business APIs.

### Assigned backend routes and application services

Santosh may own HTTP routers, request/response schemas, and application-service orchestration for a feature when the PR explicitly names those paths. Examples may include catalogue HTTP endpoints, profile/address routes, cart/serviceability routes, and admin presentation/report routes after their scope and API contract are agreed. Such work must use Satwik's agreed persistence/service interfaces. Do not edit models, migrations, or transaction-critical database code without coordination.

## Files that require Satwik coordination

- backend/app/db/**, SQLAlchemy model files as created, and backend/migrations/**.
- Transaction-critical persistence for checkout/orders, inventory reservations, payment/ledger state, idempotency and concurrency.
- docs/database.md and shared API/OpenAPI contracts.

The backend foundation currently has app/api/health.py, app/core/config.py, app/db/base.py, app/db/session.py, and app/main.py. Future path names in backend.md are proposals until created and assigned.

## Shared responsibilities and rules

Coordinate before changing API request/response fields, auth/session behavior, order states, checkout semantics, money/currency, database assumptions, environment settings, deployment or security boundaries. Update the API contract and fixture when an agreed interface changes. The server must recompute totals, validate stock/serviceability and enforce permissions. Frontend state is never authoritative for production data.

## Pull request responsibilities

- Work from the latest main on a feature branch.
- Open a feature-sized PR when the package is reviewable, not for every tiny edit.
- State exact owned paths, API contract, backend dependencies, verification commands and results, and open decisions.
- Preserve demo mode unless the feature explicitly changes it and live APIs are ready.
- Review Satwik's database/API-facing changes for UI and contract impact; request corrections before integrating mismatched payloads.

## Not assumed

Santosh is not authorized by this role document to choose payment/OTP vendors, business policies, production hosting, fees, or retention rules. Those remain open until the project owner records approval.
