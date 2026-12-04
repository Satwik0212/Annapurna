# Santosh Ownership and Working Agreement

## Role

Confirmed: Santosh handles frontend and backend. Proposed module split from the planning discussion: Santosh owns all frontend and customer-facing/operational backend modules; Satwik owns backend foundation, database and transaction-critical primitives. Shared API contracts and integration require both developers.

## Owns

`frontend/**`: React/Vite/Tailwind routes, customer/admin UI, components, client-side validation, API client, loading/error/empty states, accessibility and responsive behavior. Backend modules by agreement: catalogue, customer profile/address, cart, serviceability UI-facing endpoints, admin presentation/report endpoints. Backend code ownership must be mapped to actual files before implementation; do not assume he owns schema or migrations.

## Must coordinate before changing

API request/response schemas, auth/session design, order status names, checkout payloads, database model assumptions, shared settings, deployment files and generated OpenAPI. Do not edit Alembic migrations or core DB models without Satwik review. Do not bypass backend rules in UI or trust client totals.

## Integration duties

Use contract examples in `API contracts.md`; raise a contract change before coding against a divergent payload. Keep frontend feature code in its feature folder, avoid shared-file churn, open focused PRs, and include screenshots or clear behavior notes for UI changes. Review Satwik's API/database-facing PRs for the consumer impact.
