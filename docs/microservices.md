# Microservices and Performance

Recommendation: launch a modular monolith. Two developers and order/inventory consistency favor one deployment with clean internal boundaries. A “free” tier is not a confirmed cost: limits, terms, region and upgrade charges change, so no external vendor or zero-cost claim is approved here.

Measure first; paginate; index observed query patterns; optimize images; cache only safe public reads with invalidation. Consider external CDN/object storage, queue, search or monitoring only when needs justify their operational and privacy costs. Keep integrations behind adapters. If asynchronous work grows, use a durable queue or outbox, idempotent consumers, bounded retries and dead-letter visibility. Extraction candidates later: notifications, search indexing, image processing. Do not split payment/order/inventory without an explicit consistency plan. VPS SM 2 is a candidate, not a deployment decision.

## External service decision record

For each vendor record capability, owner, data sent, region/retention, authentication, webhook behavior, support, current/renewal/usage price, free-tier caps, export path and fallback. Re-check prices and terms at purchase time. Planning mentioned online payments, phone OTP, optional YouTube embeds and website notifications; it did not confirm gateway, SMS, email, storage, CDN or analytics vendors. Do not add dependencies without approval.

Set outbound timeouts. Retry only transient failures with bounded backoff and idempotency. For reliable asynchronous work, persist outbox events transactionally and use workers with leases, idempotent handlers and dead-letter visibility. Define checkout behavior during provider outage. Estimate products, order volume/peaks, image traffic, DB growth and latency goals before sizing. Monitor CPU, memory, disk, connections and slow queries; VPS specs are not a load test.
