# REST API Contracts

Proposed contract for coordination; business rules and providers require approval. Root `/api/v1` (domain open), JSON UTF-8, opaque string IDs, UTC ISO-8601. Money: `{ "amount_minor": 12500, "currency": "INR" }` (currency confirm). Auth scheme TBD. Mutations accept `Idempotency-Key` where indicated.

Common list: `{ "items": [], "next_cursor": null }`. Error: `{ "error": { "code": "validation_error", "message": "Readable message", "fields": [], "request_id": "..." } }`. Never expose stack traces.

| Method and path | Request | Response / rule |
|---|---|---|
| POST `/auth/register` | `{name,email?,phone,password}` | 201 customer/session; identity policy open |
| POST `/auth/login` | `{identifier,password}` | session/token; rate limited |
| POST `/auth/otp/request` | `{phone,purpose}` | challenge accepted; no code disclosure |
| POST `/auth/otp/verify` | `{challenge_id,code}` | consume once; issue session |
| GET `/products?q=&category_id=&cursor=` | query | items with variants, price, images, availability |
| GET `/products/{id}` | — | detail; only published items |
| GET `/categories` | — | `{items:[{id,name,slug,parent_id}]}` |
| GET `/cart` | — | item quantities and display prices; server recalculates checkout |
| PUT `/cart/items/{variant_id}` | `{quantity}` | updated cart; quantity positive |
| DELETE `/cart/items/{variant_id}` | — | 204 |
| POST `/serviceability/check` | `{pincode}` | `{serviceable,available_slots:[]}` |
| POST `/checkout/quote` | `{address_id,slot_id?,coupon_code?,wallet_amount_minor?}` | recalculated quote and expiry; advisory only |
| POST `/orders` | `{address_id,slot_id?,coupon_code?,payment_method,wallet_amount_minor?}` | 201 order/payment; revalidate; idempotent |
| GET `/orders` or `/orders/{id}` | cursor | caller-owned orders/status history |
| POST `/orders/{id}/cancel` | `{reason?}` | policy-allowed transition only |
| POST `/payments/webhooks/{provider}` | raw provider body | verify signature, dedupe and acknowledge |
| PATCH `/admin/orders/{id}/status` | `{status,reason?}` | role check, valid transition and audit |
| POST `/admin/inventory/adjustments` | `{variant_id,delta,reason}` | audited adjustment |
| POST/PATCH `/admin/products[/id]` | product fields | owner role; validate and audit |

Use 401 unauthenticated, 403 unauthorized, 409 stock/state conflict, 422 invalid input, 429 throttled. Never trust client prices, roles, payment status or stock. Generate OpenAPI from FastAPI and coordinate breaking changes before merge.

## Contract conventions in detail

All IDs are opaque and must not encode personal data. Unknown fields should be rejected or ignored consistently; choose strict Pydantic models for writes. Optional fields are omitted when absent, never overloaded with empty strings. `null` means explicitly cleared only where allowed. Limit and cursor are bounded (proposal: default 20, maximum 100); cursor is opaque. Lists have stable ordering, normally newest first or explicit sort key. Error `request_id` is safe to share with support. Validation errors identify field paths but never echo passwords, OTPs or secrets. Use `ETag`/`If-Match` only if concurrent admin editing needs optimistic concurrency; not required at launch.

## Detailed endpoint field rules

### Authentication and profile

`POST /auth/register` is a proposed password registration contract. `name` required 1–120 chars; email/phone normalization and which is mandatory must be decided. Password is transmitted only over TLS, never returned or logged. If OTP verification is mandatory, create a pending account and do not return an authenticated session until verified. Response customer excludes password hash and internal flags. `POST /auth/login` accepts normalized identifier and password; failures use a generic message. `POST /auth/logout` revokes current refresh/session credential and returns 204. `GET /me` returns `{id,name,email,phone,created_at}`. `PATCH /me` only allows approved profile fields; role/status cannot be changed by customer. `POST /me/deletion-requests` returns `{request_id,status,submitted_at}`; deletion workflow and retention are open.

### OTP

Request body proposal: `{ "phone": "+91...", "purpose": "recovery" }`. Return generic `{ "challenge_id":"...", "expires_in":300 }` even if destination is unknown, to limit enumeration. Verify body `{ "challenge_id":"...", "code":"123456" }`; success consumes challenge, failed attempts are bounded, and code is never in response/log. Provider, code length, expiration, delivery charges and resend cooldown are open. Separate login OTP from account recovery so challenge scope cannot be changed by client.

### Catalogue and search

Product response proposal: `{id,slug,name,description,category:{id,name,slug},images:[{url,alt}],media_video_url?,variants:[{id,sku?,label,unit,price,available}],rating_summary?}`. Never expose internal cost price or supplier notes. `GET /products` supports `q`, `category_id`, `available_only`, `cursor`, `limit`, and explicit `sort` enum. Search escaping and maximum query length are enforced. Inactive/unpublished products return 404 to public callers. Availability is a read hint and must be rechecked at checkout.

### Cart and quote

`PUT /cart/items/{variant_id}` accepts `{quantity:1}` with integer min 1 and approved maximum. The service rejects discontinued variants and merges an existing line. Cart line display price is informational. Quote response proposal: `{quote_id,expires_at,items:[{variant_id,name,quantity,unit_price,line_total}],subtotal,discount,delivery_fee,tax,total,wallet_applied,amount_due,issues:[]}`. Every monetary component uses the agreed money object. Quote is not a stock reservation unless the business explicitly chooses that behavior.

### Order creation and state responses

`POST /orders` must include `Idempotency-Key` (UUID/random opaque token), and request contains only address/slot/coupon/payment intent/wallet amount. Duplicate key by same customer returns the original result; reuse with a different normalized body returns 409. Return `{id,number,status,payment_status,items,totals,created_at,payment_action?}`. `payment_action` contains only provider-approved redirect/token data, never secret credentials. Order number is display-only; authorize access by ID and customer ownership. The server copies delivery address and line description/price into immutable order snapshots.

Proposed order states: `pending_payment`, `confirmed`, `packing`, `ready_for_dispatch`, `out_for_delivery`, `delivered`, `cancel_requested`, `cancelled`, `payment_failed`, `refund_pending`, `refunded`. This is illustrative, not approved. Implement a transition table with actor, source-state, target-state and side effects. Do not allow arbitrary PATCH of `status`. Cancellation before packing was mentioned in planning; refund/COD effects and exact edge cases remain open.

### Payment webhook

Provider-specific endpoint receives raw bytes. Verify signature and timestamp before JSON parsing or state mutation. Persist unique provider event ID and raw-payload hash (not necessarily full body) for replay detection. Match order/payment reference, amount and currency; ignore duplicate event safely; reject invalid signature. Return the provider's required acknowledgement only after durable receipt/processing policy is defined. On delayed or out-of-order events, apply monotonic transition rules and reconcile with provider API where available. Provider and exact wire format must be added in a provider-specific appendix before integration.

### Admin catalogue and inventory

Product create/update schemas must separate public product fields, variant prices and inventory quantities. Inventory change is a dedicated endpoint with signed integer delta, required reason enum/text, request id and actor audit. Do not allow product PATCH to silently change stock. Adjustment response includes resulting on-hand/reserved values and movement ID. Bulk operations need a dry-run/validation response and bounded batch size. Admin single-owner role is server enforced; UI visibility is not authorization.

## Endpoint inventory to agree before build

Required core: auth/register/login/logout/me; products list/detail/categories; address CRUD; serviceability; cart read/upsert/remove; quote; order create/list/detail/cancel; payment intent/status/webhook; admin products and variants; inventory adjustment; admin order list/detail/status; dashboard summary. Optional and approval-dependent: reviews, coupons, wallet ledger/top-up, referrals, notifications, invoices download, GPS, OTP login, bulk product editing. Do not expose optional endpoints until their business policy, authorization and data retention are defined.

## Contract versioning and compatibility

FastAPI-generated OpenAPI is the machine-readable contract. Keep example JSON fixtures for success, validation failure, auth failure and conflict. Frontend should derive TypeScript types from the agreed OpenAPI or maintain types with a documented review step; avoid hand-maintained duplicate shapes. Additive optional response properties are generally compatible; renaming/removing fields, changing enum semantics or making an optional request field mandatory is breaking. Coordinate release or create `/api/v2` if old clients must continue working. Never silently change currency units or status meanings.
