# Data Flow: Current Demo and Target Backend

## Status

**Current:** the storefront/admin prototype stores demo state in the browser through AppStoreContext/localStorage. The frontend API boundary is present but demo mode is the default and pages are not all wired to it. The backend currently exposes only root GET /health and has an empty Alembic baseline. No business API or ecommerce database flow below is implemented yet.

**Target:** the flows below are coordination designs. Their business rules, providers, endpoint payloads and persistence need approval as described in features.md, API contracts.md and database.md.

## Current health-check flow

Browser/API client -> configured backend origin -> GET /health (root, outside /api/v1) -> FastAPI health router -> safe database readiness probe -> response with service/environment/database status. If database URL is not configured, status can be not_configured. The response must not expose URL, credentials, or stack traces.

## Current demo flow

React route/page -> components -> AppStoreContext reducer -> browser localStorage -> updated React state/render. The demo can reset to seed values. This data is local to the browser and is not a customer account, server database, payment, real order or shared multi-user state.

## Target request path

Browser UI -> HTTPS -> FastAPI router -> request validation -> authenticated actor/authorization -> application service -> transaction-scoped SQLAlchemy persistence -> PostgreSQL -> response schema -> browser. The browser never connects directly to PostgreSQL. The server reloads authoritative prices, stock, permissions and serviceability.

## Target catalogue flow

Owner/admin UI -> authenticated product/category API -> route validates payload -> service checks allowed fields and product/variant rules -> Satwik-owned persistence/migration stores updates -> public catalogue query returns only published items -> frontend renders loading/empty/error/success states. Media storage provider is open. Cache only public responses and define invalidation before enabling it. Do not expose supplier notes/internal costs.

## Target checkout flow

Customer cart/address/slot -> quote request recalculates price, discounts, tax, delivery and availability -> quote returns amounts/expiry/validation issues -> order submission rechecks all authoritative inputs inside the selected transaction -> apply approved inventory rule and immutable order snapshots -> persist order/payment attempt -> payment adapter if selected -> signed provider webhook is verified and deduplicated -> durable payment/order transition -> customer reads order status. A browser redirect is not proof of payment. Reservation expiry, exact stock timing, tax, COD and refund behavior remain open.

## Target authentication and admin flow

Login/OTP request -> rate limit -> provider adapter if approved -> store one-use hashed challenge with expiry -> verify once -> issue chosen session/token. For each admin request, server validates session/role -> checks allowed action/state transition -> persistence mutation and audit record. For every customer resource, query checks ownership; changing an ID must not reveal another customer's data.

## Target wallet, referral and retry flow

Approved business event -> append-only ledger/reward record with unique idempotency source -> transaction commits state and optional outbox message -> background worker calls notification/provider with bounded retries -> idempotent result/reconciliation. Third-party calls do not share a database transaction. Never hold database locks while waiting on a provider. Wallet/referral accounting is not approved yet.

## State, privacy and failure paths

Order state machine and cancellation effects are open; docs/API contracts.md contains illustrative states only. Order snapshots preserve confirmed prices/address fields. Inventory movements record adjustments/reservations/capture/release when implemented. Deletion must retain legally required financial/order evidence while anonymizing eligible personal data under an approved policy. GPS/OTP retention is minimized; durations are undecided.

If quote is stale, revalidate and return a clear conflict/update requirement. If a provider times out, keep an explicitly reconcilable pending state and do not create a duplicate attempt without idempotency. If webhook arrives before redirect, verified webhook remains authoritative. Notification failure after durable order commit is retried separately. If the DB transaction fails, report no successful order creation.

## Module boundary and owners

Santosh owns frontend calls through the shared API client and explicitly assigned routes/application-service work. Satwik owns DB models, migrations, persistence interfaces and transaction-critical integrity. API schemas are shared; name exact file ownership per feature PR. Never return password hashes, OTP codes/challenges, provider secrets, internal audit fields, or supplier cost to customer UI.
