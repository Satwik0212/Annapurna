# Database Design: Proposed PostgreSQL Schema

## Current state versus proposal

The technology choice is confirmed: PostgreSQL with SQLAlchemy/Alembic. The current merged initial migration 20261204_0001 is intentionally empty. No tables below exist yet. This document is a proposed domain schema; Satwik owns the actual model/migration design and must close each decision gate before creating tables. Never use this proposal as evidence of a live schema.

## Shared conventions (proposal)

- Opaque UUID IDs; never encode personal data in identifiers.
- Store instants as timestamptz in UTC; return ISO-8601 UTC.
- Use integer amount_minor plus explicit ISO currency, or an approved fixed-precision NUMERIC alternative. The API draft uses amount_minor/currency. Currency and tax representation still require approval. Never use floating point for money.
- Use explicit foreign keys and named constraints. Add indexes based on real query patterns.
- Add created_at/updated_at to mutable records; actor fields where operationally needed.
- Soft-delete/archive catalog records only when history references require it. Financial/order history must not cascade-delete.

## Proposed table inventory

| Table | Core purpose and important columns |
|---|---|
| customers | Customer identity/profile, normalized email/phone where approved, password_hash if password login selected, status, timestamps |
| customer_sessions or auth_sessions | Revocable session/refresh records if selected; hashed credential, expiry, revoked_at, actor/device metadata minimized |
| otp_challenges | Hashed one-use code, purpose, destination reference, expiry, attempts, consumed_at; add only if OTP is selected |
| addresses | customer_id FK, recipient/contact, address lines, locality, normalized PIN, optional coordinates and consent metadata |
| categories | parent_id self-FK, name, unique slug, active, sort_order |
| products | category_id FK, name, unique slug, description, publish/active state, media references |
| product_variants | product_id FK, SKU unique where used, label/unit, price_minor, currency, active |
| inventory | variant_id PK/FK, on_hand, reserved, updated_at; only after stock meaning is agreed |
| inventory_reservations | order/variant, quantity, status, expires_at; if reservation model is selected |
| inventory_movements | variant, delta, reason, source reference, actor, request/idempotency reference, timestamp |
| carts and cart_items | customer or approved guest key; unique cart+variant; positive quantity |
| delivery_zones | normalized PIN/service area, active, policy reference; source of truth still open |
| delivery_slots | zone_id FK, start/end, capacity and active state; timezone/capacity policy open |
| orders | customer FK if applicable, immutable address snapshot, status, money components/currency, idempotency reference, timestamps |
| order_items | order FK, product/variant snapshots, quantity, unit/line amount and currency |
| order_status_events | order FK, previous/new status, actor, reason, request id and timestamp |
| payments | order FK, provider, reference, amount/currency, status, idempotency metadata |
| payment_events | provider-scoped event ID unique, payment FK, payload hash, received/processed timestamps |
| coupons and coupon_redemptions | rule/limits and order/customer redemption records; policy open |
| wallet_accounts and wallet_ledger | customer/currency; immutable signed entries with unique source event; include only if approved |
| referrals | referrer/referred customer, status, qualifying order and idempotent reward reference |
| reviews | customer/product/order references, rating/text, moderation status; eligibility open |
| notifications | customer, channel/type, safe payload, delivery/read state; channels/provider open |
| admin_audit_events | actor, action, entity, request id, safe change summary and timestamp |

Names and columns are design proposals, not frozen migrations. Avoid creating optional tables until the feature is approved.

## Constraints and relationships to review

- Product slug and any SKU uniqueness; category parent cannot self-reference.
- Variant price cannot be negative. Currency must be explicit.
- Cart quantity is positive; unique cart+variant prevents duplicate lines.
- Inventory values are nonnegative. reserved <= on_hand only if that definition is adopted.
- Order item quantity is positive; snapshots remain immutable after confirmation.
- Slot start precedes end; capacity is nonnegative.
- Payment/event uniqueness is scoped to provider and event/reference as appropriate.
- Wallet source event is unique to make retries safe; ledger entries are append-only.
- Customer email/phone uniqueness only after identity policy is decided; partial unique indexes may be needed for nullable fields.
- Restrict deletion of customers/products referenced by financial/order history. Use governed anonymization for personal data.

## Inventory and ledger decision gate

Candidate model: on_hand is physical stock and reserved is unexpired held stock; available = on_hand - reserved. A reservation row is keyed by order/variant with an expiry. Capture reduces on_hand and reserved consistently; cancellation/expiry releases the reservation. Alternative is deduction on order creation with compensating movement. Choose one before checkout code. Record every stock adjustment/reservation/capture/release/return as immutable movement. Wallet balance should derive from an immutable ledger or a reconciled transactional balance; accounting, expiry and refund rules are open.

## Index proposal

Start with primary/foreign-key indexes and measured query needs. Candidate indexes include products(active, category_id), unique slug/SKU, addresses(customer_id), orders(customer_id, created_at desc), orders(status, created_at), order_items(order_id), provider-scoped payment event ID, inventory movements(variant_id, created_at), delivery zones(normalized_pin), slots(zone_id, start_at), and audit events(entity, created_at)/(actor, created_at). Validate query plans; every index adds write/storage cost.

## Alembic process

One canonical revision author per feature: Satwik coordinates the schema history. Generate only after updating from latest main; inspect SQL for drops/renames; explicitly write data migrations. Test empty installation and upgrade from the previous revision. Never edit a merged/shared revision. For production use backup, staged rollout, expand/migrate/contract for breaking changes, and a forward-fix plan. Application rollback does not automatically reverse database writes.
