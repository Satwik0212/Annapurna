# Feature Catalogue

The planning summary listed these capabilities. Unless explicitly marked confirmed, behaviors below are proposals requiring business approval.

| Feature | Outcome and implementation | Status / open detail |
|---|---|---|
| Storefront | Responsive React/Vite/Tailwind product browsing | Web first confirmed |
| Accounts | FastAPI registration/login and customer-owned data | Identity/password/OTP design open |
| OTP recovery | Expiring, one-use, rate-limited provider challenge | Mentioned; provider/cost open |
| Addresses | Multiple saved addresses with PIN validation | Mentioned; fields and geography source open |
| Catalogue | Categories, products, fixed pack variants, images | Mentioned; unit/variant rules open |
| Media | Image URLs and safe YouTube embeds | Storage provider open |
| Search/filter | Query, category and availability filtering | Mentioned; search scale open |
| Reviews | Ratings and moderation | Mentioned; eligibility/moderation open |
| Cart | Persistent customer cart on server | Mentioned; guest merge open |
| Promotions | Coupons and manual discounts | Mentioned; stacking/limits open |
| Serviceability | PIN zone lookup before checkout | Multiple zones confirmed; source open |
| Delivery | Select available slot | Mentioned; capacity/fees/opening rules open |
| GPS | Optional location sharing with consent | Mentioned; retention open |
| Payments | UPI/card/netbanking through provider adapter | Mentioned; provider and costs open |
| COD | Collection at delivery | Mentioned; eligibility/reconciliation open |
| Orders | Confirmation, history, invoice and tracking | Mentioned; tax/numbering/status rules open |
| Cancellation | Customer request before packing | Prior summary; exact state transition open |
| Wallet | Ledger and partial online payment | Mentioned; accounting/refund rules open |
| Referrals | Reward tracking and issuance | Mentioned; fraud/reversal rules open |
| Notifications | Website notifications | Mentioned; email/SMS/WhatsApp not confirmed |
| Deletion | Profile deletion request workflow | Mentioned; legal retention policy open |
| Admin | Owner dashboard for products, orders, customers | Owner-only stated; single-device enforcement open |
| Inventory | Adjustments, deductions and low-stock view | Mentioned; reservation timing open |
| Reports | Revenue/order summaries | Mentioned; metric definitions open |

For all money and stock: server recomputes values; mutations are transactional and idempotent; admin actions are audited. Release order proposal: foundation/catalogue, customer/cart/orders, admin fulfilment, approved integrations/loyalty, hardening and deployment.

## Cross-feature acceptance scenarios

1. A product made inactive disappears from public catalogue and cannot be added/checked out even if stale in a cart.
2. Two customers compete for the last unit: at most one valid checkout reserves it; the other receives a clear conflict and no oversell.
3. A changed catalogue price is reflected in a new quote; a confirmed order retains its saved line price and total.
4. A payment redirect says success but webhook is absent: order remains pending until verified provider status/reconciliation.
5. A duplicate webhook or retry of the same idempotency key creates no duplicate charge, order, ledger event or reward.
6. A customer cannot read another customer's address/order/invoice by changing an ID.
7. An admin stock adjustment records actor, reason, delta and resulting stock; no silent direct stock overwrite.
8. A PIN outside service area cannot proceed to order creation; server rechecks on final submit.
9. An order cancellation request follows the approved state table and correctly releases/resolves stock/payment.
10. Deletion request preserves records required by approved retention while restricting/anonymizing personal profile data.

## Requirements requiring product-owner answers

Confirm whether registration requires phone, email or both; password vs OTP login; guest checkout; minimum/maximum quantities; product unit/variant representation; images/video ownership; review eligibility and moderation; zone source and PIN normalization; delivery cutoff/capacity/fee; tax/invoice law and numbering; coupon stacking and usage caps; order transition permissions; COD limits; cancellation cutoff/refunds; wallet funding/refunds/expiry; referral eligibility/reversal; notification channels/consent; deletion and retention. Until answered, UI copy must avoid promising a particular rule.
