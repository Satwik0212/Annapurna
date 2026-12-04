# REST API Contracts — Proposed Business API

## Implementation status first

Only GET /health currently exists in backend/app/api/health.py, at the root path. The backend has no implemented business endpoints and no ecommerce tables. The routes below are proposed contracts for coordinated future work; frontend adapters do not prove that an endpoint exists. FastAPI-generated OpenAPI and accepted fixtures become the machine-readable authority when endpoints are implemented.

## Shared conventions

- Business API prefix: /api/v1. Health remains GET /health outside that prefix.
- JSON UTF-8 over HTTPS. IDs are opaque strings (UUID proposal), never personal data.
- Timestamps are UTC ISO-8601. Page results use {"items":[],"next_cursor":null}; cursor is opaque and limit bounded (proposal default 20, max 100).
- Money is {"amount_minor":12500,"currency":"INR"}; currency has not been approved. Never use floats. Persist agreed units consistently.
- Authentication/session method and token transport are OPEN. Do not ship a guessed scheme. Customer resources require ownership checks; admin routes require server-side authorization.
- Mutating/retryable operations use Idempotency-Key where specified. Duplicate same-key/same-request returns the original result; same key with a different normalized request returns 409.
- Common error: {"error":{"code":"validation_error","message":"Readable safe message","fields":[{"path":"quantity","code":"min_value"}],"request_id":"opaque-id"}}. Never echo passwords, OTPs, secrets or stack traces.
- Expected statuses: 400 malformed request, 401 unauthenticated, 403 forbidden, 404 unavailable/not found, 409 state/stock/idempotency conflict, 422 field validation, 429 rate limited, 5xx unexpected server failure.

## Proposed endpoint catalogue

| Method/path | Request | Response and required behavior |
|---|---|---|
| GET /health | none | Current root health payload described below; not under /api/v1 |
| POST /api/v1/auth/register | {name,email?,phone?,password} | 201 customer/session only if identity/verification policy permits; never return hash |
| POST /api/v1/auth/login | {identifier,password} | session/token per chosen auth design; generic failure; throttled |
| POST /api/v1/auth/logout | authenticated session | 204; revoke current session/refresh credential |
| POST /api/v1/auth/otp/request | {phone,purpose} | generic {challenge_id,expires_in}; only if OTP/provider selected |
| POST /api/v1/auth/otp/verify | {challenge_id,code} | consume once; issue chosen session; bounded attempts |
| GET /api/v1/me | authenticated | {id,name,email?,phone?,created_at} |
| PATCH /api/v1/me | approved profile fields only | updated public profile; reject role/status fields |
| GET /api/v1/addresses | authenticated | {items:[Address]} for caller only |
| POST /api/v1/addresses | AddressInput | 201 Address; validate normalized PIN |
| PATCH /api/v1/addresses/{id} | allowed address fields | updated caller-owned address |
| DELETE /api/v1/addresses/{id} | none | 204; preserve order snapshots |
| GET /api/v1/categories | optional parent_id/active | {items:[{id,name,slug,parent_id}]} |
| GET /api/v1/products | q?,category_id?,available_only?,sort?,cursor?,limit? | {items:[Product],next_cursor}; public items only |
| GET /api/v1/products/{id} | none | Product detail; unpublished item is not public |
| GET /api/v1/cart | authenticated or approved guest key | Cart with quantities/display prices; prices informational |
| PUT /api/v1/cart/items/{variant_id} | {quantity} | Updated Cart; integer positive and bounded |
| DELETE /api/v1/cart/items/{variant_id} | none | 204 |
| POST /api/v1/serviceability/check | {pincode} | {serviceable,available_slots:[]}; source/shape open |
| POST /api/v1/checkout/quote | {address_id,slot_id?,coupon_code?,wallet_amount_minor?} | Quote with totals, expiry, issues; advisory, not a reservation unless decided |
| POST /api/v1/orders | {address_id,slot_id?,coupon_code?,payment_method, wallet_amount_minor?}; Idempotency-Key required | 201 Order and optional payment_action; revalidate price/stock/serviceability in transaction |
| GET /api/v1/orders | cursor?,limit? | caller-owned {items:[Order],next_cursor} |
| GET /api/v1/orders/{id} | none | caller-owned Order with allowed status history |
| POST /api/v1/orders/{id}/cancel | {reason?} | state/policy-allowed cancellation only; explicit stock/payment effects |
| POST /api/v1/payments/webhooks/{provider} | raw provider bytes/signature headers | verify signature, deduplicate, validate amount/currency, durable handling before ack |
| GET /api/v1/admin/orders | filters/cursor/limit | authorized admin list |
| PATCH /api/v1/admin/orders/{id}/status | {status,reason?} | authorized valid transition + audit; reject arbitrary transition |
| POST /api/v1/admin/products | ProductInput | authorized product; inventory is not silently set here |
| PATCH /api/v1/admin/products/{id} | allowed product fields | authorized update and audit |
| POST /api/v1/admin/inventory/adjustments | {variant_id,delta,reason} | audited movement + resulting stock; permission required |

Optional reviews, coupons, wallet/referral, notification, invoice, GPS and bulk endpoints require their own approved policies and payloads before implementation. Provider webhook wire formats cannot be finalized until a provider is selected.

## Core response shapes (proposals)

Money:

    {"amount_minor":12500,"currency":"INR"}

Product:

    {"id":"opaque-id","slug":"tomatoes","name":"Tomatoes","description":"...","category":{"id":"cat-id","name":"Vegetables","slug":"vegetables"},"images":[{"url":"https://...","alt":"Fresh tomatoes"}],"variants":[{"id":"variant-id","label":"500 g","unit":"g","price":{"amount_minor":12000,"currency":"INR"},"available":true}]}

Quote:

    {"quote_id":"opaque-id","expires_at":"2026-12-04T18:00:00Z","items":[{"variant_id":"variant-id","quantity":1,"unit_price":{"amount_minor":12000,"currency":"INR"},"line_total":{"amount_minor":12000,"currency":"INR"}}],"subtotal":{"amount_minor":12000,"currency":"INR"},"discount":{"amount_minor":0,"currency":"INR"},"delivery_fee":{"amount_minor":0,"currency":"INR"},"tax":{"amount_minor":0,"currency":"INR"},"total":{"amount_minor":12000,"currency":"INR"},"amount_due":{"amount_minor":12000,"currency":"INR"},"issues":[]}

Order response proposal: {id,number,status,payment_status,items,totals,created_at,payment_action?}. Order items and delivery address are immutable snapshots. payment_action may contain only provider-approved redirect/public token data, never private provider credentials.

## Field and security rules

- Registration identity fields, normalization and required identifiers remain open. Password is TLS-only, never logged/returned; verification policy must be selected.
- OTP responses never reveal the code or whether a destination is registered; challenges are hashed, purpose-bound, expiring, one-use and rate-limited if OTP is adopted.
- Catalogue query length, sort enum, cursor and limit are bounded. Do not expose supplier cost, internal notes, private inventory or audit data.
- Cart display prices are hints. Quote/order always re-read prices, discount rules, tax, delivery, stock and serviceability from the server.
- Address/order IDs are authorized by customer ownership. Admin role is enforced by server for every admin route.
- Order states shown by existing demo are not authoritative. Illustrative proposed states are pending_payment, confirmed, packing, ready_for_dispatch, out_for_delivery, delivered, cancel_requested, cancelled, payment_failed, refund_pending and refunded; approve a transition table before coding.
- Verify payment webhook signature over the raw body, persist event identity/hash, deduplicate, match order/reference/amount/currency and reconcile delayed/out-of-order events. Redirect alone never confirms payment.
- Inventory changes use a dedicated audited adjustment endpoint; product PATCH must not silently overwrite stock. Bulk mutations, if approved, need bounded size and dry-run/validation behavior.

## Current health contract

GET http://localhost:8000/health currently returns a safe shape such as:

    {"status":"ok","service":"annapurna-api","environment":"development","database":"ready"}

The database value may be ready, not_configured, or unavailable. This is liveness/readiness information, not proof that business APIs are live.

## Contract change and compatibility process

Before a feature starts, approve its payload fixture and schema. Implement backend OpenAPI and frontend type/adapter together against that fixture. Additive optional response fields are generally compatible; renaming/removing fields, changing enum meanings, currency units or making optional fields mandatory is breaking. Coordinate a compatible rollout or version path. Never silently change money or state semantics.
