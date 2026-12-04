# System Architecture

## Baseline and proposed topology

Confirmed stack: React/Vite/Tailwind, FastAPI, PostgreSQL, SQLAlchemy, Alembic, REST. Proposed topology: browser -> HTTPS/DNS -> Nginx serving built frontend and proxying `/api/v1` -> FastAPI -> private PostgreSQL. Provider adapters connect to payment/OTP services; encrypted backups go off-server. Host IT Smart VPS SM 2 was evaluated as suitable, but purchase/provider is not final.

## Boundaries

Frontend modules: storefront, customer account, cart/checkout, order history, admin, shared API client. Backend modules: auth, catalogue, cart, pricing, serviceability/slots, orders, inventory, payments, wallet/referrals, notifications, admin/audit. PostgreSQL is source of truth. Begin as a modular monolith; see microservices.md.

## Environments and release

Local, staging and production use isolated databases and credentials. `.env.example` contains names only. Apply Alembic migrations in a controlled release step after backup; do not auto-migrate on production startup. Hosting plan, OS image, static hosting, domain, TLS, backup retention, RPO/RTO and monitoring remain open. A single VPS is simple but is a shared failure boundary and requires team-managed patching and recovery.

## Network and process proposal

Expose only HTTPS (and tightly restricted SSH/admin access). Firewall blocks public PostgreSQL. Nginx terminates TLS, serves static build or redirects to selected static host, forwards API requests to a loopback-bound FastAPI process, sets request size/time limits and forwards request IDs. Run app under a dedicated unprivileged account or container; PostgreSQL uses a dedicated data volume and least-privilege app role. Exact deployment method (systemd vs containers), OS release, and host are open. Do not publish a database port to the internet for developer convenience.

## Availability and backups

Agree RPO (maximum acceptable data loss) and RTO (recovery time) before launch. A production backup is not complete until restore is tested. Back up database plus required media/config metadata; encrypt, isolate credentials and store outside the VPS. Define daily/weekly retention and deletion schedule. Monitor disk, memory, database connections, TLS expiry, app health, backup age and failed payment callbacks. Host provider snapshots alone are not assumed sufficient unless restore and retention behavior are verified.

## Deployment sequence proposal

Build frontend into immutable static assets; build/pin backend dependencies; review migration; create verified backup; apply migration once; deploy backward-compatible app; smoke test; monitor; retain prior artifact for rollback. For incompatible schema changes use expand/contract. Store release identifier and migration version. Rollback application does not automatically roll back database changes.

## Operational ownership

Before go-live name a person for VPS access, security updates, backup/restore, domain renewal, payment reconciliation, incident response and deploy approval. These responsibilities and any support costs are open, not implicitly assigned by developer feature ownership.
