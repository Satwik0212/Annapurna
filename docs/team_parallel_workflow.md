## Annapurna Parallel Development Workflow

### Purpose and working rules

This is the current coordination guide for Satwik and Santosh. The repository is a monorepo with frontend/, backend/, and docs/ at its root.

1. main is the shared stable branch. Do not commit directly to it.
2. Work on feature-sized branches and open a PR when the agreed package is reviewable.
3. Use shared contracts and fixtures to work independently. Avoid waiting unless the task truly depends on a merge or decision.
4. Update the API contract and notify the other owner before changing a shared request/response shape.
5. Satwik owns database schema, SQLAlchemy models, Alembic migrations, and transaction-critical persistence.
6. Santosh owns frontend behavior and integration, and can implement agreed API route/service work when a feature package explicitly assigns those paths. Each PR must state the backend paths Santosh owns.
7. Business behavior marked open remains undecided until Satwik/project owner confirms it. Demo values and vendor examples are not approvals.
8. Never commit credentials or real customer/payment data.

### Repository baseline — PR #5

PR #5, “chore: organize frontend and backend monorepo,” is the proposed common starting point. It moves the app into frontend/, includes the backend foundation under backend/, keeps shared documents under docs/, and updates root setup/CI.

Until PR #5 is merged, do not create another structural move or competing baseline PR. Review and fix PR #5 on its branch. Independent planning or fixture work may continue if it does not assume the new branch is already in main.

After PR #5 merges, both developers update local main from GitHub and create feature branches from that same integrated base. The target structure is frontend/ for React/Vite and browser demo, backend/ for FastAPI/SQLAlchemy/Alembic/backend tests, and docs/ for contracts/schema/workflow.

PR #5 establishes infrastructure only. It does not finish the ecommerce product or implement production APIs.

### Phase status

| Phase | Status | Notes |
|---|---|---|
| Monorepo/backend foundation | In PR #5; pending merge when written | Frontend move, backend skeleton, empty migration, docs and CI |
| Frontend API boundary | Already present in proposed baseline history | Demo remains default; most business APIs are placeholders |
| Phase 2: catalogue | Not started | Confirm product/variant, category, stock, visibility, image decisions |
| Phase 3: address/cart/orders | Not started | Confirm account, checkout, order status, stock, cancellation and delivery rules |
| Phase 4: admin and approved business features | Not started | Inventory, fulfillment, auth, coupons, wallet/referrals, payments after gates |
| Phase 5: finishing and deployment | Not started | Hosting is unselected; production readiness/sign-off required |

Do not start Phase 1 again: its API boundary and backend skeleton are part of the proposed baseline. Phase 2 is next after PR #5 merges into the shared main branch.

### Ownership

#### Satwik — database and persistence

Owns backend/app/db/, SQLAlchemy models, assigned repository/persistence modules, backend/migrations/, and database schema changes in docs/database.md. Leads transaction semantics, constraints, idempotency, concurrency safety, and data integrity. Avoid changing frontend behavior or Santosh-owned screens/adapters without coordination.

#### Santosh — frontend and assigned API integration

Owns frontend/src/, frontend/public/, frontend package/config files, frontend API adapters, and UI wiring for agreed endpoints. May own backend route/service implementation when explicitly assigned by a feature PR and aligned with Satwik's persistence/data contract. Avoid changing database models, migrations, or persistence semantics without Satwik's agreement. Do not silently change shared API/schema agreements.

#### Shared files

Changes to docs/API contracts.md, docs/database.md, root README.md, .github/workflows/, and root .gitignore must be called out in the PR. Agree on one canonical contract/fixture before parallel branches edit the same agreement.

## Phase 2 — Catalogue and product administration

**Decision gate:** Confirm one default variant versus multiple variants, category hierarchy, stock representation, public visibility of inactive products, image URL/storage ownership, and mapping from demo price/unitLabel/stockQuantity to the proposed schema. Record confirmed choices; leave undecided items open.

**Satwik package:** Own catalogue schema, migration, persistence, agreed backend read/write endpoints, constraints, and tests. Include request/response examples. Do not add speculative business fields.

**Santosh package:** Own typed frontend adapters and storefront/admin catalogue integration against the agreed fixture. Preserve demo mode. Include loading, empty, error, retry, and pagination behavior required by the accepted contract. Do not alter persistence models or invent endpoints.

**PR order:** Merge backend contract/schema work before dependent live UI integration. Both can draft against the same agreed fixture. Santosh updates his branch and verifies live integration when endpoints are available; demo mode remains usable.

## Phase 3 — Address, cart, and orders

**Decision gate:** Confirm guest versus authenticated checkout, account/auth method, order states/transitions, stock reservation/deduction timing, idempotency, cancellation cutoff and stock restoration, delivery zone/slot rules, and price/address snapshots.

**Satwik:** Own schema, migrations, transaction-safe persistence for addresses/cart/orders/inventory movements, and idempotency/concurrency tests after semantics are approved.

**Santosh:** Own assigned API route/service work, typed frontend calls, and account/address/cart/checkout/order UI integration. Keep demo checkout usable until live integration is verified.

**PR order:** Agree fixtures first. Merge persistence/schema and API contracts before dependent UI. Separate backend and frontend PRs when useful; both can proceed against the fixture.

## Phase 4 — Admin operations and approved business features

Each row is a feature package with named owners, contract, checks, and merge order.

| Package | Satwik lead | Santosh lead | Required decision |
|---|---|---|---|
| Inventory | Schema, movements, constraints | Admin screens and API integration | Adjustment reasons and stock semantics |
| Fulfillment | Transitions and audit persistence | Admin/customer screens and integration | Status, cancellation, refund policy |
| Authentication | Identity/session persistence and security review | Login/account UI and assigned route integration | Password/OTP method and provider |
| Coupons | Redemption constraints and calculation persistence | Coupon UI and integration | Eligibility, stacking, limits |
| Wallet/referrals | Immutable ledger, idempotency, persistence | Customer/admin UI and integration | Rewards, expiry, accounting rules |
| Payments | Payment state/event persistence and webhook support | Checkout handoff/status UI | Provider, sandbox, fees, webhook behavior |

These are work-split proposals, not product decisions or provider selections. Confirm the decision gate before implementation.

## Phase 5 — Final finishing and deployment

Both developers work from integrated main using focused release PRs.

1. Satwik reviews migrations, constraints, concurrency, backups/restores, and recovery.
2. Santosh reviews responsive behavior, accessibility, error/loading states, and demo-only behavior.
3. Together validate API/OpenAPI compatibility, authorization, secret handling, payment webhook behavior, logs, and environment separation.
4. The project owner chooses hosting, domain/DNS/TLS, deployment, backup retention, recovery goals, monitoring, and operating owner. Host IT Smart VPS SM 2 is only a candidate; no provider is selected here.
5. Deploy to staging, rehearse representative flows, backup restore, and rollback/forward-fix.
6. Deploy production only after legal, pricing, delivery, payment, and other business details are approved.

### PR checklist

Every feature-sized PR states outcome/user behavior; author, reviewer, exact paths and dependencies; contract, fixtures, migrations and docs changed; exact checks/results; confirmed decisions/open gaps; and migration/deployment/configuration risks.

### Avoiding delays and confusion

- Use one shared fixture for the active feature.
- Work independently against that fixture while the other layer progresses.
- State dependency and merge order in every PR.
- Do not repeat PR #5 baseline work as a new Phase 1 task.
- If an unanswered decision blocks one part, continue independent parts and record the blocked part.
- Resolve incompatible contracts before merging.
