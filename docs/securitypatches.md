# Security Requirements

## Identity and web

Adaptive password hashing; short-lived, revocable sessions; OTP one-use, expiring, hashed and rate-limited; no account enumeration. Enforce authorization on every API route and object ownership checks. Use HTTPS, secure headers, restrictive CORS, CSRF defense when cookie sessions are used, schema validation, output escaping, request limits and throttling. Strong admin credentials; MFA recommended. Define “single-device” precisely.

## Money and infrastructure

Verify payment webhooks against raw body signatures, deduplicate provider IDs, check amount/currency and enforce state transitions. Idempotency for checkout; immutable payment/wallet ledger; never store card PAN/CVV. PostgreSQL private-only with least-privilege roles. Secrets never enter Git, frontend bundles or logs. Patch OS/dependencies, restrict SSH/firewall, encrypt off-server backups, monitor completion and rehearse restore.

## Privacy and operations

Minimize address/GPS retention; approve deletion and legal order-retention rules. Redact OTPs, passwords, tokens, full addresses and payment secrets from logs. Audit admin mutations. Define production access, incident contact, credential rotation and rollback ownership.

## Prelaunch checks

- [ ] TLS and security headers; route-level authorization and ownership checks
- [ ] OTP/session limits; webhook signature/replay/idempotency review
- [ ] Checkout concurrency and ledger reconciliation
- [ ] No secrets in repository/build; DB not publicly reachable
- [ ] Encrypted backup and successful restore rehearsal
- [ ] OS/dependency patches; privacy/retention notices approved
- [ ] Incident and rollback owner assigned

## Threat-to-control map

| Threat | Example | Control |
|---|---|---|
| Account takeover | OTP brute force | Per-account/IP limits, generic responses, alerts |
| IDOR | Change order ID in URL | Ownership check on every backend query |
| Price tampering | Browser submits lower total | Recalculate prices, discounts, tax and delivery server-side |
| Overselling | Concurrent last-item checkout | Atomic reservation and transaction safety |
| Fake payment | Forged redirect/replayed webhook | Signature, deduplication, amount match, reconciliation |
| Admin compromise | Stolen owner password | MFA recommendation, revocation and audit |
| Injection/XSS | Malicious review/search | Parameterized SQL, validation, output escaping |
| Session attack | CSRF or theft | Cookie flags, CSRF defense, CSP and rotation |
| Secret leakage | Key committed/bundled | Secret scanning, protected config, rotation plan |
| Data loss | VPS failure/ransomware | Isolated encrypted backups and restore rehearsal |
| Abuse cost spike | OTP spam | Rate caps, quotas, cost alerts and budget owner |
| Privacy exposure | Address in logs | Redaction, retention limits and access audit |

## Patch response

Inventory OS, Python and frontend dependencies. Review advisories on a defined cadence; urgently patch exploitable issues through staging and controlled deployment. Pin dependencies with lockfiles and update deliberately. Remove unused packages. Track affected version, exposure, data impact, mitigation, owner and verified remediation. Installation success alone is not a security review.

## Production access

Use named accounts, MFA and least privilege for hosting, GitHub and payment dashboards. Restrict SSH, separate app credentials from migration/backup credentials, log privileged access without secrets, and revoke access when roles change. Exact provider capabilities must be checked after selection.
