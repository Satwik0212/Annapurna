# Annapurna Farm Fresh & Organics — Project Handover Index

This directory is the shared planning and implementation reference. Read the status labels before using any proposed design as a requirement.

- **Confirmed**: recorded as an explicit project decision in prior planning.
- **Current**: verified in the merged repository as of the shared baseline commit 728a2ab (2026-12-04).
- **Proposal**: recommended design not yet implemented or approved as a business rule.
- **Open**: requires Satwik/project-owner decision before dependent behavior is built.

## Documents

- [project_idea.md](project_idea.md) — goals, scope, actual repository layout
- [features.md](features.md) — feature behavior, outcomes, implementation status and decision gates
- [data flow.md](data%20flow.md) — current demo flow and proposed server flows
- [architecture.md](architecture.md) — implemented baseline versus target topology/deployment
- [backend.md](backend.md) — backend files that exist and proposed backend boundaries
- [API contracts.md](API%20contracts.md) — proposed versioned API contracts; not implemented except root health
- [microservices.md](microservices.md) — modular monolith guidance and external-service decision record
- [securitypatches.md](securitypatches.md) — security requirements and launch checks
- [santosh.md](santosh.md) and [satwik.md](satwik.md) — ownership boundaries
- [database.md](database.md) — empty current migration and proposed future schema
- [github.md](github.md) — shared branch, commit, review and merge process
- [team_parallel_workflow.md](team_parallel_workflow.md) — current phase status and feature-sized work sequencing

## Confirmed planning baseline

The planning record identifies a web-first B2C grocery product, React/Vite/Tailwind frontend, Python/FastAPI backend, PostgreSQL with SQLAlchemy/Alembic, and REST. It describes one fulfillment warehouse, multiple PIN-code delivery areas, and owner-only administration. Host IT Smart VPS SM 2 was evaluated as a candidate only; purchase, term, domain, and production hosting are not confirmed. No provider cost is approved as final.

## Current shared code baseline

PR #5 is merged to main as commit 728a2ab. The repository has frontend/, backend/, docs/, root README.md, and frontend CI. The frontend remains a demo backed by browser-local state by default; a typed API boundary is present. The backend currently provides configuration, SQLAlchemy session/connectivity foundation, an empty Alembic baseline, and GET /health. There are no ecommerce tables or implemented business API routes in this baseline. See team_parallel_workflow.md for next phase status.

## Consistency rules

1. PostgreSQL is authoritative for production business state; the browser must never connect to it directly.
2. Keep the system a modular monolith unless measured needs and an approved operational plan justify separation.
3. Treat API contracts and database schema as proposals until the feature's decision gate is closed. Do not imply that a planned endpoint/table exists because it appears in a document.
4. Satwik owns database models, Alembic migrations, database foundation, and transaction-critical persistence. Santosh owns frontend and assigned API route/service work. Shared contracts and boundaries are coordinated before implementation.
5. Server code recalculates money, stock, serviceability, permissions, and payment state. A browser redirect is never proof of payment.
6. Keep hosting, payment/OTP vendors, fees, legal claims, delivery rules, wallet/referral economics, retention, backup policy, and operations ownership open until approved.

## How to use this pack

For a feature, read its entry in features.md, then the relevant database proposal, API contract, data flow, and role files. Close only the decisions needed by that feature and record who approved them in the feature PR. Keep docs and code changes together. If an interface changes, update the contract, backend implementation, frontend type/adapter, and examples in one coordinated change. If docs disagree, stop dependent implementation and resolve the disagreement in a docs/contract PR.

## Next implementation sequence

1. Shared baseline is established: PR #5 has merged; do not repeat the repo move, backend skeleton, or API boundary as new Phase 1 work.
2. Phase 2 is catalogue and product administration. First agree product/variant, category, price/currency, stock, public visibility, and image ownership; then publish one fixture/OpenAPI example.
3. Build catalogue persistence/API and storefront/admin integration against the same fixture, in coordinated feature-sized PRs.
4. Proceed to address/cart/orders only after checkout, inventory, order-state, cancellation, delivery, and idempotency decisions are approved.
5. Add admin/business integrations only after their policy/provider/cost gates are decided.
6. Complete staging, operational/security checks, restore rehearsal, and production sign-off in the separate final finishing/deployment phase.

## Source-of-truth and change policy

These docs describe a mixture of confirmed decisions and future proposals; they are not evidence of purchases or approvals. Record decisions with date and approver. Never store secrets, real credentials, or real customer data in docs or Git.
