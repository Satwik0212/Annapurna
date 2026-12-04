# Annapurna Farm Fresh and Organics Handover

This pack is the shared implementation reference. **Confirmed** means explicitly stated in planning; **Proposal** is an implementation recommendation; **Open** means owner approval is needed. Start with this index and consult API, database, architecture, and ownership documents together.

## Files

- [project_idea.md](project_idea.md) product and repo layout
- [features.md](features.md) behaviors, outcomes and implementation
- [data flow.md](data%20flow.md) module and lifecycle flows
- [architecture.md](architecture.md) runtime and deployment design
- [backend.md](backend.md) FastAPI boundaries and operations
- [API contracts.md](API%20contracts.md) integration payloads
- [microservices.md](microservices.md) modularity and performance
- [securitypatches.md](securitypatches.md) controls and launch checklist
- [santosh.md](santosh.md), [satwik.md](satwik.md) ownership boundaries
- [database.md](database.md) proposed relational model
- [github.md](github.md) collaboration workflow

## Confirmed baseline

React + Vite + Tailwind; Python + FastAPI; PostgreSQL + SQLAlchemy + Alembic; REST. B2C grocery website first, mobile later; one centralized warehouse and multiple PIN-code delivery zones; owner-only admin was described. Host IT Smart VPS SM 2 was assessed as viable, not confirmed purchased or final. Provider costs are unresolved.

## Consistency rules

Start as a modular monolith. PostgreSQL is authoritative. Frontend never connects to the database. Satwik owns schema, migrations, database foundation and transaction-critical primitives; Santosh owns frontend and customer-facing/operational backend modules. Both coordinate contracts. Validate all money, stock, payment and permissions server-side. Payment redirect is not proof of payment; verified webhook/reconciliation is required.

## Decisions still needed

Hosting purchase/term, domain/DNS/TLS, payment and OTP providers, delivery fees/slots, taxes, cancellation/refunds, wallet/referral accounting, product units, retention/deletion, backup destination/retention, and monitoring/operations owner. No costs are asserted as final.

## How to use this pack

Before coding a feature, read its entry in `features.md`, persistence design in `database.md`, payload in `API contracts.md`, and ownership in `santosh.md`/`satwik.md`. Record approved answers to open decisions here and update affected files in the same pull request. Proposed payloads are coordination baselines pending agreement. When documents disagree, reconcile the interface first, then update all related documents together.

## Proposed implementation sequence

1. Approve decisions and repository layout; establish local/staging setup and `.env.example`.
2. Define entities, constraints, Alembic baseline and OpenAPI skeleton.
3. Deliver catalogue and admin product maintenance.
4. Deliver auth, address, serviceability, cart and quote; agree contract before UI integration.
5. Deliver checkout, inventory concurrency, order state machine and an approved payment/COD path.
6. Deliver fulfilment/reporting, then only approved promotions, wallet/referrals and notifications.
7. Stage production-like deployment, restore test, security review, runbook and launch approval.

## Source of truth policy

This is a planning baseline, not proof of purchases or approved business rules. Record decisions with date and approver. Secrets and real customer data never belong in documentation or Git.
