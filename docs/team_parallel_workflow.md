# Annapurna Parallel Development Workflow

## Purpose

This guide splits implementation between Satwik and Santosh so each person can make progress independently, then integrate through ordered pull requests. It is based on the current GitHub repository, which is a React/Vite/TypeScript frontend demo using a shared `localStorage` store, plus the handover documents. The production backend and database do not exist in the current repository yet.

Use this workflow for feature-sized PRs: a complete user-visible capability or technical foundation with a defined outcome. Avoid requiring a PR after every tiny coding task. Keep large features divisible into parallel work packages with agreed interfaces.

## Working rules

1. `main` is the stable, integrated branch. No direct commits to `main`.
2. Each person works on a separate branch and opens a PR when their complete work package is reviewable.
3. No one waits for another PR to merge just to start work. Use the shared interface agreements below and local mocks/stubs until integration.
4. If an API or database decision changes, update the contract and notify the other person before continuing dependent code.
5. Satwik owns database foundation, SQLAlchemy models, Alembic migrations and transaction-critical persistence. Santosh owns the frontend and customer-facing/operational API integration. Shared contracts require both to review.
6. Do not put real payment, OTP, customer, or production credentials/data in demo fixtures or Git.
7. Feature behavior that the planning documents label **open** must be decided before that behavior is implemented. Do not make a coder or AI silently decide it.

## Repository baseline and target layout

The repository uses a monorepo layout with separate `frontend/` and `backend/` directories at the root:

```text
frontend/
  src/
  public/
  package.json
  vite.config.ts
  tailwind.config.js
  .env.example
backend/
  pyproject.toml
  alembic.ini
  .env.example
  app/
    main.py
    api/
    core/
    db/
  migrations/versions/
docs/
  API contracts.md
  database.md
  team_parallel_workflow.md
SPEC.md
README.md
```

Run frontend `npm` scripts from `frontend/` and backend Python/Alembic commands from `backend/`.

## Before Phase 1: one short joint setup

This is the only planned synchronous alignment point before parallel work begins. It should be a short written agreement in a GitHub issue or project note, not a long meeting.

Agree these interface items first:

- Backend directory name: proposed `backend/`.
- API prefix: proposed `/api/v1`.
- Local API port and CORS origin: choose values and record them in `.env.example`.
- IDs: choose UUIDs or another opaque ID format.
- Money representation: proposed integer minor units plus currency; confirm currency before real checkout.
- Product relationship: current demo has product-level `price`, `unitLabel`, and `stockQuantity`; proposed backend introduces product variants and inventory. Decide whether the current demo product maps to one default variant initially.
- API contract source: `docs/API contracts.md` plus generated FastAPI OpenAPI.
- Branches and PR order: use the sequence below.

If unresolved business rules do not block a foundation task, record them as open and proceed without implementing dependent behavior.

# Phase 1 — Independent foundation work

## Satwik work package: backend skeleton and database baseline

Create branch `feat/backend-foundation`. Own only new `backend/**` files and the database section of `docs/database.md`.

Implement:

1. FastAPI app construction and `/health` endpoint.
2. Typed environment configuration and safe `.env.example` (placeholder values only).
3. PostgreSQL SQLAlchemy engine/session setup; no secret committed.
4. Alembic wired to model metadata, with a minimal initial migration or a clearly documented empty baseline.
5. Local setup instructions for starting the API and database.
6. A basic backend README section documenting startup and migration commands.

Do not implement product, cart, order, payment, auth, or inventory business APIs in this PR. Keep the database schema empty/minimal until the shared product mapping is agreed.

**Satwik opens PR #1:** `Backend foundation: FastAPI and database setup`.

## Santosh work package: frontend API seam and mock adapter

At the same time, create branch `feat/frontend-api-boundary`. Own `src/lib/api/**`, `src/config/**` only if needed, and a small number of integration points explicitly listed in the PR. Do not alter product/order business behavior yet.

Implement:

1. A centralized API client with configurable base URL and common error handling.
2. A mock/demo adapter that continues to use the existing `AppStoreContext` so the demo remains functional while backend endpoints are incomplete.
3. A documented switch or configuration boundary between demo adapter and API adapter, defaulting to demo mode until the backend is ready.
4. API types that mirror only the agreed health/catalogue contract; do not duplicate speculative schemas.
5. A short README note for local frontend-to-backend URL configuration.

Do not replace the local store across every page in this PR. Keep the existing demo usable and avoid requiring Satwik’s backend PR to merge first.

**Santosh opens PR #2:** `Frontend API boundary with demo fallback`.

## Phase 1 PR sequence and integration

1. Santosh may open PR #2 before Satwik’s PR; it must build with demo mode and must not require a live API.
2. Satwik opens PR #1; Santosh reviews setup impact. Merge Satwik’s PR first if the frontend contract needs the API base path or `.env.example` conventions.
3. Rebase/update Santosh’s branch and merge PR #2 after confirming demo behavior still works.
4. Both update shared docs with any actual choices made. Neither PR changes shared contracts silently.

**No-blocking rule:** Santosh can finish the client abstraction against a mock. Satwik can finish the server skeleton without frontend code. Integration is only needed for the health check smoke step.

# Phase 2 — Catalogue and product administration

## Contract freeze before coding

Agree the product response and admin product fields in `API contracts.md`. Specifically resolve: one default variant vs variants now; stock representation; category hierarchy; whether inactive products are hidden publicly; image URL ownership. Product photos and business claims remain demo/config data unless approved.

Write one small OpenAPI example or JSON fixture that both branches use. Once agreed, treat the payload shape as frozen for this feature.

## Parallel work packages

### Satwik: catalogue persistence and read API

Branch `feat/catalogue-backend`. Add SQLAlchemy models/migration for categories, products, variants (if chosen), and inventory. Add read endpoints for public categories/product listing/detail. Add admin write endpoints only if these are in the agreed scope. Include safe pagination and filtering. Keep schema and route payloads aligned to the fixture.

Open PR `Catalogue API and persistence`. Include migration impact and sample requests/responses.

### Santosh: storefront/admin API integration

Branch `feat/catalogue-ui-integration`. Add API adapter methods and switch catalogue pages/admin product screens to the backend when configured. Preserve demo mode and current demo data fallback. Add loading, empty, error and retry states. Do not edit database models or invent endpoint fields.

Open PR `Connect catalogue screens to API`. This branch may use mocked responses matching the agreed fixture and need not wait for Satwik’s PR to merge.

## Merge order

Merge Satwik’s catalogue API PR first after review. Santosh updates branch against it and verifies the integration, then merges. If contract changes are necessary, update fixture/docs and both PRs before merging either.

# Phase 3 — Address, cart, and order creation

This phase has more transaction risk. Split into parallel packages, but do not start checkout integration before the order and stock semantics are agreed.

## Joint decisions required

- Guest checkout or authenticated-only checkout.
- Whether accounts use password, OTP, or both; provider selection can remain deferred for local development.
- Order statuses and allowed transitions.
- Whether stock is reserved at checkout or deducted at order creation.
- Cancellation cutoff and how stock is restored.
- Delivery zone/slot behavior and which values are placeholders.
- How demo `price` maps to the production price field and what is snapshotted on an order.

## Parallel packages

**Satwik:** own schema and transaction-critical services for addresses/cart/orders/inventory movements. Implement idempotent order creation and concurrency-safe stock rule only after the rule is approved. Open PR `Order and inventory persistence`.

**Santosh:** implement frontend API calls and migration from demo adapter for account/address/cart/checkout/order pages against agreed fixtures; keep demo checkout available in demo mode. Open PR `Connect cart and order flows`.

**Merge:** Satwik’s API/schema PR first; Santosh’s integration second. Both can code independently against fixtures before merge.

# Phase 4 — Admin operations and approved business features

Run work packages independently where the shared contract is stable:

| Work package | Satwik lead | Santosh lead | Gate before start |
|---|---|---|---|
| Inventory administration | adjustments, movements, constraints | admin inventory UI/API | adjustment reasons and stock semantics |
| Order fulfillment | transition table, audit persistence | admin order screens and customer tracking | statuses and cancellation/refund policy |
| Authentication | identity/session schema and security | login/account UI | auth method and OTP decision |
| Coupons | redemption constraints and server calculation | coupon UI | discount/stacking/limits rules |
| Wallet/referrals | immutable ledger and idempotency | customer/admin UI | reward, expiry, refunds and accounting rules |
| Payments | payment attempts/events/webhook verification | checkout payment handoff/status UI | provider selected; never use simulated state in production |

For each row: agree request/response fixture, assign one PR per independently reviewable layer, merge backend first, then frontend integration. Provider integrations are not started until provider credentials, sandbox, webhook behavior, costs and ownership are approved.

# Phase 5 — Final finishing and deployment

Both developers work from the integrated default branch and create focused release PRs as needed.

1. Satwik reviews migration sequence, DB constraints, concurrency, backup and restore procedure.
2. Santosh reviews all routes, responsive UI, error states, accessibility, and removal/labeling of demo-only behavior.
3. Together verify API docs/OpenAPI, authorization, secrets, payment webhook handling, logs and environment separation.
4. Agree hosting provider, domain/DNS/TLS, deployment method, backup destination/retention, recovery objectives, monitoring and operational owner. Host IT Smart VPS SM 2 remains only a candidate in the planning record.
5. Deploy to staging; rehearse a production-like order and rollback/forward-fix process; test restore from backup.
6. Deploy production only after business rules and legal/contact/pricing details are approved.

## PR template for every feature

```markdown
## Outcome
What complete behavior is delivered?

## Scope and ownership
Author, reviewer, files/modules, and dependent PRs.

## Contract/schema
Endpoints or migration changes; link updated docs/OpenAPI/fixtures.

## Verification
Commands/checks run and results. Manual steps/screenshots where useful.

## Decisions and gaps
Approved decisions used; remaining open items; demo-only behavior.

## Risk and rollout
Migration/rollback notes, environment/config changes, and safe deploy order.
```

## Preventing waiting and confusion

- Use mocked API fixtures so frontend work can proceed before backend completion.
- Keep Satwik’s schema/migration PRs separate from Santosh’s frontend integration PRs.
- Agree only the interface needed for the feature, not the entire future platform.
- Use one PR per coherent layer/feature package; dependent PRs may be drafted in parallel.
- Assign a named reviewer and state merge order in the PR description.
- If blocked by an unanswered business decision, continue independent work and mark the dependent portion as blocked rather than choosing a rule silently.
- Do not merge incompatible PRs merely to unblock work; resolve contract mismatch first.

## First practical sequence

1. Create a GitHub issue titled `Phase 1: parallel backend foundation and frontend API boundary` and paste the two work packages above.
2. Satwik starts `feat/backend-foundation`; Santosh starts `feat/frontend-api-boundary` independently.
3. Each opens a PR when their work package is complete; Santosh can open first because demo mode remains self-contained.
4. Review/merge backend foundation, then validate and merge frontend boundary.
5. Before Phase 2, do a short written agreement on product/variant/stock mapping and publish a shared catalogue fixture.

## Explicitly not decided by this workflow

This guide does not select a payment gateway, OTP provider, hosting vendor, deployment technology, tax/invoice rules, live delivery pricing, wallet accounting, or production authentication policy. Those remain open in the handover documents. It also does not require a PR for every tiny task; each package is intended to represent a meaningful completed work outcome.
