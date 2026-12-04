# System Architecture

## Status labels

**Current** means present in merged main commit 728a2ab. **Target proposal** means recommended future design only. The production topology below is not deployed, and no hosting vendor has been selected.

## Current implemented baseline

- Monorepo with frontend/, backend/, docs/, and .github/workflows/frontend-ci.yml.
- Frontend: existing React/Vite/TypeScript demo, browser-local state default, centralized API boundary under frontend/src/lib/api/.
- Backend: FastAPI app, settings, SQLAlchemy base/session/connectivity, Alembic configuration and empty initial migration.
- Backend HTTP route: GET /health at the root path. No catalogue, authentication, checkout, order, payment, or admin business endpoint has been implemented in the baseline.
- Database: PostgreSQL is the selected development database technology; the committed migration contains no ecommerce tables.

## Target logical architecture (proposal)

Browser UI -> HTTPS -> versioned REST API -> FastAPI routers -> application/domain services -> SQLAlchemy persistence -> PostgreSQL. The browser never connects to PostgreSQL. PostgreSQL is the system of record for accepted production business data. Payment, OTP, email/SMS, media and other vendor adapters are optional boundaries, not current integrations.

Keep a modular monolith: storefront/customer, admin, auth, catalogue, cart/pricing, serviceability/slots, orders/inventory, payments, wallet/referrals, notifications, and audit modules can be internal packages sharing one deployable backend. See backend.md and microservices.md. Extract services only after measurable need and an operations plan.

## Proposed frontend/backend boundary

Frontend calls documented APIs through the shared client. API contracts in docs/API contracts.md describe future interfaces; only root GET /health currently exists server-side. API mode must not imply the rest of those endpoints are ready. Demo mode remains the supported default until feature integrations are implemented and verified.

## Environments and release (proposal)

Local, staging, and production must use isolated databases and credentials. Backend and frontend environment templates contain safe placeholders only. Apply Alembic migrations as a reviewed release step; do not run production migrations on every application startup. Hosting, OS image, static hosting, domain, TLS, backup retention, RPO/RTO and monitoring are open.

## Deployment topology (not selected)

A candidate VPS design could place Nginx/TLS in front of static frontend assets and a loopback-bound FastAPI process, with PostgreSQL private to the host/network. Another option is separate static frontend and managed backend/database hosting. No provider, deployment method (systemd/container), OS release, firewall rule set or cost is confirmed. Do not expose PostgreSQL publicly for developer convenience. Host IT Smart VPS SM 2 was evaluated only as a candidate.

## Availability, backups and operations

Before production, agree acceptable data loss (RPO), recovery time (RTO), backup destination/encryption/retention, restore operator and incident ownership. A backup is not verified until restore is rehearsed. Include database and required media/config metadata. Monitor disk, memory, DB connections, app health, TLS expiry, backup age and payment callback/reconciliation status if payments are added.

## Deployment sequence (proposal)

Build immutable frontend assets; install/pin backend dependencies; review migration; create and verify backup; apply migration once; deploy a compatible app version; smoke-test; monitor; retain a rollback/forward-fix plan. For breaking schema work use expand/migrate/contract. Application rollback does not automatically reverse database writes.

## Operations ownership

Before launch name people responsible for host access, patches, backup/restore, domain renewal, payment reconciliation, incident response and deploy approval. Developer feature ownership does not automatically assign production operations or support costs.
