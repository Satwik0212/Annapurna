# Modular Monolith, Performance and External Services

## Current status

The merged application is one React/Vite frontend plus a small FastAPI backend foundation. No separate microservices, queue, CDN, object storage, external search, monitoring service, payment provider or OTP provider is currently selected/implemented by this baseline. GET /health is the only backend route.

## Architecture recommendation

Start with a modular monolith: one backend application with clear internal boundaries and one PostgreSQL database. A separate service for each feature would add deployment, network, monitoring, security and operating work before there is a measured need. Keep integrations behind small adapters so a later change does not spread vendor-specific code through core flows.

Potential future internal modules: catalogue, customer/auth, cart/pricing, serviceability, orders/inventory, payment, wallet/referrals, notifications and audit. These are not separate deployable services. Candidates that could be extracted later, only if measured volume/team/availability requirements justify it, include notifications, search indexing or image processing. Do not split order/payment/inventory across services without an explicit consistency and recovery design.

## Performance sequence

1. Measure real response time, request volume/peak, image traffic, DB growth and slow queries.
2. Bound payload size, paginate results, validate query limits, optimize image formats/size and add indexes only for observed query plans.
3. Cache only safe public reads with explicit expiry/invalidation. Never cache private customer or authorization data in shared caches.
4. Add durable asynchronous processing only for work that can be retried safely. Use transactional outbox, leased workers, idempotent handlers, bounded retries and visible dead-letter handling when required.
5. Size hosting from workload and recovery requirements; VPS specs alone are not a load test.

## External-service decision record

No vendor or zero-cost/free-tier assumption is approved by this document. Planning mentioned online payments, phone OTP, optional YouTube embeds and website notifications, but did not confirm gateway, SMS/email/WhatsApp, storage, CDN, analytics or queue vendors.

Before selecting a vendor, record: capability, owner, data sent, region/retention, authentication, security model, webhook behavior, support, current and renewal/usage prices, free-tier caps, export/migration path, outage fallback and test environment. Verify terms and prices at purchase time. Keep actual keys in protected runtime configuration, never in Git or frontend bundles.

## Reliability rules

Set outbound timeouts. Retry only transient failures and only when operation is idempotent. Do not hold database locks during network waits. Decide what checkout does during provider outage. Monitor CPU, memory, disk, database connections, slow queries, backup age and provider reconciliation when those integrations exist. Host IT Smart VPS SM 2 remains only an evaluated candidate, not a selected host.
