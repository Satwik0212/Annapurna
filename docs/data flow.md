# Data Flow

## Request path

Browser -> HTTPS -> Nginx/edge -> FastAPI router -> auth/schema validation -> domain service -> SQLAlchemy transaction -> PostgreSQL -> response schema -> browser. The browser never accesses PostgreSQL. Server reloads prices, stock, permissions and serviceability.

## Catalogue

Admin UI submits product/category/variant change -> protected API -> service validates -> transaction persists -> storefront reads published products -> filtering/pagination -> UI. Media is URL/object storage (provider open). Cache only safe public reads and provide invalidation.

## Checkout and payment

Customer cart/address/slot -> quote endpoint recalculates price and availability -> order submission revalidates inside transaction -> reserve stock and snapshot lines/totals -> pending order/payment -> provider adapter -> verified signed webhook -> deduplicate provider event -> transaction updates payment/order and ledger -> customer reads status. Redirect alone never proves payment. COD follows a distinct collection state. Reservation expiry, refund and exact stock timing are open.

## Auth and admin

OTP request -> rate limits -> provider -> hashed short-lived challenge -> one-time verification -> session. Admin request -> server role/session check -> allowed state transition -> database update plus audit record. Every customer resource checks ownership.

## Wallet/referrals and retries

Proposed append-only ledger entries arise from approved business events, with unique idempotency keys. Third-party calls cannot share a DB transaction: use pending state, retry-safe handlers, webhook reconciliation and eventually an outbox for durable events. Do not hold database locks during network waits.

## Ownership and data boundary

Santosh's frontend calls only documented REST endpoints through the shared API client. Santosh's proposed catalogue/cart/address endpoint modules translate HTTP into service calls. Satwik owns models, database access, Alembic history and transaction primitives. API schemas are shared. Never send password hashes, OTP challenges, provider secrets, internal supplier cost or audit internals to customer UI.

## State transitions and retention

Order flow proposal: cart -> quote -> pending payment/confirmation -> confirmed -> packing -> dispatch -> delivered, with cancellation/refund branches requiring approval. Payment has independent states and must reconcile with order state. Inventory movements record each adjustment/reservation/capture/release. Customer changes update profile/address; checkout snapshots address and product/price; admin mutation emits audit event. Deletion must preserve records required by approved retention while anonymizing eligible profile data. GPS and OTP data should be minimized and short-lived; durations are open.

## Failure paths

If quote becomes stale, checkout rechecks and returns updated price/stock conflict. Provider timeout leaves a pending record for reconciliation; do not create another intent without idempotency. Webhook may arrive before browser return and remains authoritative. Notification failure after order commit is retried separately and cannot roll back purchase. If database commit fails, do not claim order creation.
