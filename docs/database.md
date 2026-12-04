# PostgreSQL Schema Proposal

Schema is proposed because the planning chat selected PostgreSQL/SQLAlchemy/Alembic but did not approve table-level details. Satwik owns schema and migrations. Use UUID or equivalent opaque primary keys, UTC timestamps, foreign keys, explicit constraints, indexes based on query patterns, and soft deletion only where policy requires it.

## Core entities

| Table | Key fields and relationships |
|---|---|
| customers | id, name, email/phone unique as approved, password_hash, status, created_at |
| addresses | id, customer_id FK, recipient/contact/address fields, pincode, optional coordinates/consent |
| categories | id, parent_id self-FK, name, slug, active, sort_order |
| products | id, category_id FK, name, slug, description, active, media references |
| product_variants | id, product_id FK, SKU, pack label, unit, price_minor, active |
| inventory | variant_id PK/FK, on_hand, reserved, updated_at; nonnegative checks |
| carts / cart_items | customer_id unique cart; variant FK, quantity positive, unique cart+variant |
| delivery_zones | id, pincode, active, service rules |
| delivery_slots | id, zone FK, start/end UTC, capacity, active |
| orders | id, customer_id FK, address snapshot, status, totals, payment state, created_at |
| order_items | id, order_id FK, variant/product snapshot, quantity, unit price and line total |
| order_status_events | order_id FK, old/new status, actor, reason, timestamp |
| payments | id, order_id FK, provider, provider reference, amount, currency, status |
| payment_events | provider event ID unique, payment FK, received/processed timestamps |
| inventory_movements | variant FK, delta, reason, order/reference, actor, timestamp |
| coupons / coupon_redemptions | rule fields, usage limits, customer/order references |
| wallet_accounts / wallet_ledger | customer FK; immutable signed entries and unique source event |
| referrals | referrer/referred customer FKs, status, qualifying order |
| reviews | customer/product/order FKs, rating, text, moderation status |
| notifications | customer FK, type, safe payload, read_at, created_at |
| admin_audit_events | actor, action, entity, request ID, safe change summary |

## Integrity rules

Prices and order lines are snapshots; historical order totals do not change when catalogue prices change. Use integer minor units with an explicit ISO currency (INR likely; confirm) or PostgreSQL NUMERIC with fixed scale. Do not use float. Unique constraints prevent duplicate SKU, provider event and wallet source event. Inventory updates are atomic and nonnegative. Wallet ledger is append-only; balance reconciliation is required. Store payment tokens only if provider design and security review permit; never store card security codes.

## Decisions before migrations

Confirm currency/tax representation, variant unit model, stock reservation lifecycle, order state machine, address snapshots, deletion/retention, coupon stacking, wallet/referral accounting, invoice fields/numbering and whether guest carts exist. Use Alembic revisions; never manually edit an already-shared migration. Large changes use expand/migrate/contract.

## Relationship and delete policy proposal

One customer has many addresses, orders, reviews, notifications and wallet entries; one cart per authenticated customer; one category may parent many child categories and contain many products; one product has one or more variants; one variant has one inventory record; one order has many immutable order items, status events and payment attempts. A zone has many slots. A coupon has many redemptions. A referral connects referrer and referred customer, with uniqueness rules preventing repeated reward attribution.

Use `ON DELETE RESTRICT` for financial/order history references. Prefer status/archival flags for catalogue records referenced by orders. Customer deletion must be a governed anonymization/deletion workflow; do not cascade-delete orders or financial ledgers. Purge or anonymize personal data only according to approved retention policy. Address snapshot on order preserves fulfilment evidence even if a saved address changes.

## Columns and constraints to consider

All mutable entities: `created_at`, `updated_at`; selected records also `created_by`, `updated_by`. Use `timestamptz` and UTC. `customers.email_normalized` and/or `phone_e164` have unique indexes only when present; database constraint must match the chosen identity policy. Product `slug` and variant SKU unique. `product_variants.price_minor >= 0`; inventory `on_hand >= 0`, `reserved >= 0`, and `reserved <= on_hand` if that is the adopted definition. Cart quantity positive. Ratings within approved range (likely 1–5; confirm). Slot start precedes end and capacity is nonnegative. Payment provider reference and event ID uniqueness scoped to provider. Ledger source event unique to make retries safe.

## Index proposal (validate with queries)

Index foreign keys used in joins. Products: active/category/slug; variants: product/active/SKU; addresses by customer; cart items by cart; orders by `(customer_id, created_at DESC)` and `(status, created_at)`; order items by order; payment events by provider/event ID unique; inventory movements by variant/time; delivery zones by normalized PIN; slots by zone/start; audit events by entity/time and actor/time. Do not add every possible index: writes and disk cost increase; verify query plan before/after.

## Inventory and ledger semantics

Choose one inventory definition and use it everywhere. Proposal: `on_hand` is physically sellable stock count; `reserved` is stock held for unexpired checkout/order; available is `on_hand - reserved`. Reservation rows keyed by order/variant record quantity and expiry. On confirmation, reduce on_hand and reserved consistently; on cancellation/expiry, release reservation. Alternative is deduction at order creation with compensating movement. Pick one before writing endpoints. Maintain immutable `inventory_movements` for receipts, adjustments, reservation capture/release and returns. Wallet ledger entries are signed, immutable, currency-specific; calculate balance by sum or a transactionally maintained balance reconciled to sum.

## Alembic operating procedure

One migration author (Satwik) per revision. Pull latest before generating. Inspect generated SQL for unwanted drops/renames; add data migration explicitly. Test an empty install and upgrade from prior schema. Avoid destructive migration combined with code rollout: expand schema, deploy compatible code, backfill, then contract in a later release. Back up before production migration and define a forward-fix if rollback would lose writes. Never alter a revision already merged/shared.
