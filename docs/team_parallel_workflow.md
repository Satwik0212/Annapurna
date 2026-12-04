# Annapurna Parallel Development Workflow

## Purpose and working rules

This workflow splits work between Satwik and Santosh while keeping one shared repository and one common main branch. The repository is already a monorepo: frontend/, backend/, and docs/ sit at the repository root.

1. main is the shared stable branch. Do not commit directly to main.
2. Start each work package from the latest main and use one feature branch. Open a PR when the complete feature/package is reviewable; tiny internal steps do not need separate PRs.
3. Keep work in the existing repository structure. Do not make a parallel project folder or review-only clone part of the development workflow.
4. Work independently against agreed fixtures/contracts when possible. State dependencies and merge order in the PR so neither person waits unnecessarily.
5. Satwik owns database schema, SQLAlchemy models, Alembic migrations, and transaction-critical persistence. Santosh owns the frontend and assigned backend routes/services. Shared contracts are coordinated.
6. Business decisions marked Open remain open until Satwik/project owner confirms them. Demo values and vendor examples are not approval.
7. Never commit credentials, real customer/payment data, or local .env files.

## Shared baseline — already completed

PR #5, “chore: organize frontend and backend monorepo,” was merged to main on 2026-12-04 as merge commit 728a2ab. Both developers should work from that integrated main. Do not redo the directory move or re-create the skeleton/API boundary as Phase 1.

What the baseline actually delivers:
- Frontend app and its API boundary under frontend/; demo remains the default and existing pages are not all wired to the live API.
- Backend foundation under backend/: FastAPI app, configuration, PostgreSQL SQLAlchemy session/connectivity setup, Alembic configuration and an intentionally empty initial migration.
- Root docs, README, ignore rules, and frontend build CI for PRs to main.
- Implemented backend business endpoints: none yet. GET /health is the root health route.

The baseline is not a production ecommerce backend and contains no domain tables.

## Phase status and next work

| Phase | Status | Output / gate |
|---|---|---|
| Shared repo/backend foundation | Complete and merged | PR #5 / commit 728a2ab |
| Frontend API boundary | Present in baseline history | Demo default; business endpoints are not live |
| Phase 2: catalogue | Next | Agree product, variant, category, price, stock, visibility and image contract before build |
| Phase 3: address/cart/orders | Later | Requires approved checkout, inventory, order state, cancellation and delivery rules |
| Phase 4: admin and approved business features | Later | Inventory, fulfillment, auth, coupons, wallet/referrals, payments only after decision gates |
| Phase 5: final finishing and deployment | Separate final phase | Provider, domain, backup/restore, security and business sign-off remain open |

## Ownership boundaries

### Satwik — backend data and database

Owns PostgreSQL schema, SQLAlchemy models and persistence mappings, Alembic migrations, database constraints/indexes, and transaction-critical persistence/data-integrity behavior. Current foundation paths include backend/app/db/ and backend/migrations/. When future models/services are added, make the exact files explicit in each PR. Satwik leads stock consistency, idempotency, ledger persistence and migration review.

Avoid editing Santosh-owned frontend screens/adapters or changing the shared API shape without coordination.

### Santosh — frontend and assigned backend route/service work

Owns frontend/src/, frontend/public/, frontend package/config, storefront/admin UI, API client/adapters and frontend integration. Santosh also handles backend route and application-service work when assigned in a feature package, such as HTTP request/response mapping and non-persistence business orchestration. Coordinate service interfaces with Satwik before touching transaction-critical persistence.

Avoid editing SQLAlchemy models, Alembic migrations, or database transaction primitives without Satwik's agreement. Do not treat client-side checks or totals as authoritative.

### Shared responsibilities

API contracts, fixtures, generated OpenAPI compatibility, root README, team workflow and security-sensitive cross-cutting behavior require explicit coordination. A PR changing shared files should name who owns each part and who reviews it. Avoid parallel edits to the same contract or migration.

## Phase 2 — Catalogue and product administration

### Decision gate before implementation

Agree and record: one default variant versus multiple variants; category hierarchy; product and variant fields; unit/pack representation; currency and money shape; price ownership; stock/on-hand/reservation meaning; inactive/unpublished visibility; image URL/storage ownership; pagination/filter behavior. These are currently open unless an owner records a decision.

Create one representative JSON fixture/OpenAPI example from the agreed contract. The API contract document is a proposed coordination draft until this gate is approved.

### Satwik package

Own catalogue tables/models, migration, constraints, persistence and transaction/data-integrity tests. Implement the persistence-facing API behavior as agreed with Santosh. Include upgrade notes and sample database/API behavior. Do not create speculative schema fields.

### Santosh package

Own typed API adapter methods and storefront/admin catalogue integration, plus assigned route/schema/service paths agreed in the PR. Preserve demo mode. Implement loading, empty, error, retry and pagination states required by the accepted contract. Do not invent response fields or modify Satwik-owned persistence without agreement.

### PR sequencing

The two can work in parallel against the shared fixture. Merge schema/persistence/API availability before relying on the live API in the UI. Santosh then updates his branch, verifies the live path, and keeps demo mode functional. If a single PR is cleaner, declare file ownership and migration reviewer explicitly.

## Phase 3 — Address, cart and orders

Before dependent implementation, confirm guest versus authenticated checkout; auth/session mechanism; address fields; PIN/serviceability source; delivery slots/capacity/fees; order states/transitions; stock reservation or deduction timing; idempotency behavior; cancellation cutoff/refunds; price/tax/address snapshots; payment versus COD behavior.

Satwik leads schema, migrations and transaction-safe address/cart/order/inventory persistence, including concurrency/idempotency tests. Santosh leads frontend screens/adapters and explicitly assigned HTTP routes/services. Agree fixtures first; publish the backend and frontend work packages with merge order. Quote is advisory unless a reservation rule is explicitly approved; order submission must revalidate authoritative values.

## Phase 4 — Admin and approved business features

Treat each package as a feature-sized unit with owner, accepted contract, authorization, tests, and dependencies.

| Package | Satwik lead | Santosh lead | Decision gate |
|---|---|---|---|
| Inventory | Schema, movements, constraints, consistency | Admin experience and assigned API routes | Stock semantics and adjustment reasons |
| Fulfillment | Transition/audit persistence | Admin and customer screens/routes | Statuses, cancellation and refund rules |
| Authentication | Identity/session persistence and security review | Login/account UI and assigned route/service work | Password/OTP method and provider |
| Coupons | Redemption constraints and persistence | Coupon UI and route integration | Eligibility, stacking and limits |
| Wallet/referrals | Ledger/idempotency/persistence | Customer/admin UI and integration | Rewards, expiry, refunds/accounting |
| Payments | Payment state/event persistence, webhook verification support | Checkout handoff/status and assigned routes | Provider, sandbox, fees and webhook rules |

These assignments are a proposed division of work, not provider or product approval.

## Phase 5 — Final finishing and deployment

This is a separate release phase after feature scope is integrated.

1. Satwik reviews migrations, constraints, concurrency, backups/restores and data recovery.
2. Santosh reviews responsive UI, accessibility, loading/error states, API behavior and demo-only boundaries.
3. Together verify OpenAPI/contracts, authorization, secrets, webhook verification, logs, environment separation and release checklist.
4. The project owner selects hosting, domain/DNS/TLS, deployment method, backup destination/retention, recovery objectives, monitoring, and operations owner. Host IT Smart VPS SM 2 remains a candidate; do not claim it is purchased or selected.
5. Deploy to staging; exercise approved flows, restore backup, and rehearsal rollback/forward-fix.
6. Production launch requires approved legal, pricing, delivery, payment, privacy and operational details.

## Pull request definition of done

Every feature-sized PR states: outcome; author/reviewer and paths owned; API/schema fixture and migration impact; exact checks and results (never claim unrun checks); confirmed decisions and open gaps; deployment/configuration or rollback risks. Merge only after required CI is green and review feedback is addressed.

## Avoiding waits and confusion

- Keep one shared repository and one main; the local folder both developers cloned is the common project.
- Make feature branches from the latest main and open PRs back to main.
- Use fixtures/mocks to progress UI while backend is in progress.
- Never restart completed baseline tasks just because docs use an older phase number.
- If a decision blocks one part, keep working on independent parts and name the blocked dependency.
- Update affected docs in the same PR when a contract or approved decision changes.
