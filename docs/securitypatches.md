# Security Requirements and Launch Checklist

## Current implementation boundary

This document is a target security checklist, not a claim that all controls are present. The merged baseline has basic environment settings, a root health route and local backend foundation. It does not yet implement customer/admin business routes, authentication, payments, checkout or production hosting. Security review must be repeated as each feature is added.

## Identity, sessions and web

- Choose password, OTP, cookie-session or token policy before live account integration.
- Use adaptive password hashing, short-lived revocable sessions, and purpose-bound OTP challenges that are hashed, one-use, expiring and rate-limited if OTP is selected.
- Use generic auth responses to limit account enumeration.
- Enforce authorization on every API route and customer resource ownership on every query. Admin UI visibility is not authorization.
- Require HTTPS, restrictive CORS, request/schema validation, output escaping, request-size limits and abuse throttling.
- For cookie sessions: HttpOnly, Secure, SameSite, CSRF defense for state-changing requests, rotation and revocation. For bearer tokens: define refresh rotation/revocation and XSS mitigations; avoid long-lived tokens in localStorage.
- Define “single device” precisely before implementing it. MFA is recommended for admin access; exact provider/security setup remains open.

## Money, inventory and infrastructure

- Recalculate prices, discounts, tax, delivery and stock server-side; use idempotency and transaction safety.
- Verify payment webhooks over raw-body signatures, deduplicate provider events, validate amount/currency and enforce state transitions. A redirect is not payment proof.
- Keep payment/wallet ledgers immutable and reconcile them if those features are approved. Never store card PAN/CVV.
- Keep PostgreSQL private and use least-privilege application/migration roles. Never publish a DB port to the public internet.
- Keep secrets out of Git, frontend bundles, URLs, screenshots and logs. Patch OS and dependencies; restrict SSH/firewall; encrypt off-host backups and rehearse restore.

## Privacy, logging and operations

Minimize address/GPS/OTP retention. Obtain consent for optional location data. Approve deletion, anonymization and legal financial/order retention rules. Redact passwords, OTPs, tokens, full addresses and payment secrets from logs. Audit admin mutations. Define production access, incident contact, credential rotation and rollback ownership before launch.

## Threat-to-control map

| Threat | Example | Required control |
|---|---|---|
| Account takeover | OTP brute force | Per-account/IP throttles, generic response, alert/revoke process |
| IDOR | Change an order ID | Ownership check on every backend access |
| Price tampering | Browser lowers total | Recompute price/discount/tax/delivery on server |
| Overselling | Concurrent last-unit order | Atomic reservation/update and database constraints |
| Fake payment | Forged redirect/replayed event | Verify signature, deduplicate, amount match, reconcile |
| Admin compromise | Stolen owner credential | MFA recommendation, session revocation, audit trail |
| Injection/XSS | Search/review payload | Parameterized queries, validation, context-safe output |
| Session attack | CSRF or token theft | Cookie flags/CSRF or approved token rotation, CSP and XSS mitigation |
| Secret leak | Key committed/bundled | Secret scanning, protected config, rotate leaked credentials |
| Data loss | VPS outage/ransomware | Isolated encrypted backup and successful restore drill |
| Abuse cost spike | OTP spam | Quotas, rate caps, cost alerts and named budget owner |
| Privacy exposure | Address in logs | Redaction, retention limits and access audit |

## Prelaunch checks

- [ ] HTTPS/TLS and security headers; production CORS allowlist
- [ ] Route-level authorization and customer ownership tests
- [ ] Auth/session/OTP limits and revocation reviewed
- [ ] Webhook signature, replay, amount/currency and idempotency tests (if payments selected)
- [ ] Checkout concurrency, stock consistency and ledger reconciliation reviewed
- [ ] No secrets in repository or built frontend; database not publicly reachable
- [ ] Encrypted backup and successful restore rehearsal
- [ ] OS/dependency patch process, privacy/retention notices approved
- [ ] Named incident, access, backup and rollback owners

## Patch response

Inventory OS and frontend/backend dependencies. Review advisories on a defined cadence and urgently patch exploitable issues through staging and controlled deployment. Pin dependencies with lockfiles and update deliberately. Track affected version, exposure, data impact, mitigation, owner and verified remediation. Installation success is not a security review.

## Production access

Use named accounts, MFA and least privilege for hosting, GitHub and payment dashboards. Separate app credentials from migration/backup credentials. Restrict and audit privileged access without logging secrets. Revoke access when responsibilities change. Confirm provider-specific capabilities after selection.
