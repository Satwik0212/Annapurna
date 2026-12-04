# Satwik Ownership and Working Agreement

## Role

Confirmed: Satwik handles backend and database. Proposed module split: Satwik owns database foundation, models/migrations and transaction-critical primitives; Santosh owns frontend and customer-facing/operational backend modules. Both coordinate contracts and integrations.

## Owns

`backend/app/db/**`, SQLAlchemy base/session and database configuration; `backend/app/models/**`; `backend/migrations/**`; constraints/indexes and shared transaction helpers. Proposed transaction-critical services: stock reservation, checkout/order creation and payment ledger state transitions. Agree exact files before implementation because the earlier plan also assigned Santosh backend work.

## Must coordinate before changing

API schemas, product/variant semantics, order states, inventory reservation timing, money/currency representation, auth/session design, migrations affecting Santosh-owned modules and deployment config. Avoid changing public payloads without documenting and coordinating the API contract.

## Integration duties

Use additive migrations where possible; review migration SQL, test against staging, backup before production changes and document rollback/forward-fix. Provide stable model/service interfaces; never expose ORM internals as API contracts. Review Santosh PRs that affect persistence assumptions and keep sample data synthetic.
