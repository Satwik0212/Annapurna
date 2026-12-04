# Feature Catalogue and Status

This document describes planned product behavior, not proof that it exists in code. “Current” means present in main baseline; “Planning” means discussed but not fully implemented; “Open” means owner decision required before dependent behavior is built.

| Feature | Intended outcome / implementation direction | Status and open decision |
|---|---|---|
| Storefront | Responsive React/Vite/Tailwind grocery browsing and shopping | Current demo exists; production API integration incomplete |
| Admin | Owner-facing product/order/inventory operations | Current demo exists; server authorization and APIs absent |
| API boundary | Shared client, demo/API mode and typed adapters | Present; demo remains default; most server routes do not exist |
| Backend foundation | FastAPI settings, PostgreSQL session, Alembic, health | Current foundation; empty migration; root GET /health only |
| Catalogue | Categories, products, variants, search and availability | Planned; product/variant/unit/visibility/image rules open |
| Accounts | Registration, login, profile and customer-owned records | Planned; identifier, password/session policy open |
| OTP/recovery | Expiring one-use challenge and throttling | Mentioned; provider, purpose, costs, limits and auth method open |
| Addresses | Saved delivery addresses and PIN association | Planned; required fields, validation/geography source open |
| Serviceability/delivery | Check PIN and available delivery options | Multiple PIN areas recorded; source, slot capacity, fee/cutoff open |
| Cart/quote | Persist items and server-computed quote | Planned; guest cart, quantity limits, reservation semantics open |
| Checkout/orders | Revalidate and create durable order snapshots | Planned; guest/auth, statuses, taxes, numbering, idempotency open |
| Payments/COD | Provider adapter and verified status; COD collection flow | Mentioned; provider, fees, refund, COD/reconciliation rules open |
| Inventory | Stock movement and safe low-stock behavior | Planned; on-hand/reserved/deduct timing open |
| Coupons | Server-side eligibility and redemption | Demo examples only; stacking/limits/discount rules open |
| Wallet/referrals | Ledger-backed balance/reward tracking | Mentioned/demo placeholders; accounting, expiry, refund/fraud rules open |
| Reviews | Verified reviews and moderation | Mentioned; eligibility/moderation rules open |
| Media | Product image hosting and optional video | Provider/ownership/retention open; safe URL/embed rules required |
| Notifications | Order/status communication | Website notifications mentioned; email/SMS/WhatsApp vendors/channels not selected |
| GPS | Optional location-assisted address input | Optional proposal; consent, precision, retention open |
| Deletion/privacy | Customer data request and retention workflow | Mentioned; legal retention/anonymization policy open |
| Reports | Revenue/order summaries | Demo screens exist; metric definitions/permissions open |

## Acceptance invariants for future implementation

1. Unpublished/inactive products cannot be added or checked out, including from a stale cart.
2. Concurrent checkout for the last unit cannot oversell; one request may receive a clear conflict.
3. New quotes use current price; confirmed orders retain their agreed price/address snapshot.
4. Payment redirect alone cannot mark a payment complete; verified provider event or approved COD collection is required.
5. Duplicate idempotency key/webhook does not create duplicate order, charge, ledger event or reward.
6. A customer cannot access another customer's address/order/invoice by changing an ID.
7. Stock adjustment records actor, reason, delta and result; product edits cannot silently overwrite inventory.
8. Backend rechecks PIN serviceability and delivery choice at final order creation.
9. Cancellation follows the approved transition table and correctly resolves stock/payment effects.
10. Deletion preserves required records and handles personal profile data under approved retention rules.

## Decision gate before each feature

Confirm only the decisions needed by the feature, record approver/date in its PR and update API/database docs with the implementation. In particular resolve identity method, guest checkout, product unit/variant model, currency/tax, search scale, delivery source/slots/fees, payment/COD, status transitions, cancellation/refunds, wallet/referrals, notification consent and retention. UI copy must not promise undecided behavior.
