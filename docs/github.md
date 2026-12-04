# GitHub Collaboration Guide

## Repository setup

Monorepo is a proposal. Protect the default branch; require pull requests and at least one review where practical. Add `.gitignore` for `.env`, virtual environments, build outputs, local databases, uploads, logs and IDE secrets. Commit `.env.example` with placeholder names only.

## Daily workflow

1. Pull latest default branch before starting.
2. Create focused branch: `feat/catalogue-api`, `feat/cart-ui`, `fix/stock-race`.
3. Keep one logical change per branch; avoid editing another owner's files without coordination.
4. Commit clear, small changes. Never commit secrets or real customer/payment data.
5. Open PR with purpose, affected modules, contract/schema changes, migration notes, screenshots when UI changes, and manual verification notes.
6. Review for behavior, security, API compatibility, migration impact and ownership overlap.
7. Resolve review, merge only after required checks, then delete branch and update local checkout.

## Conflict prevention

Santosh owns frontend and customer-facing/operational backend modules. Satwik owns DB foundation, models/migrations and transaction-critical backend primitives. Exact overlapping backend files must be agreed before work begins. API changes are shared: update `API contracts.md`, OpenAPI and both implementations in one coordinated change. Satwik reviews schema/migrations; Santosh checks frontend contract impact. Never have two branches independently edit the same migration; coordinate a single migration owner.

## Pull request safety

Do not force-push shared branches, merge unreviewed migrations, or deploy from a feature branch. Keep commits reversible. For production schema changes, take a verified backup, use a reviewed migration and documented rollback/forward-fix. Secrets belong in protected deployment configuration, not GitHub files or issues.

## Suggested branch and review map

Examples: `feat/catalogue-ui` (Santosh), `feat/catalogue-api` (coordinated), `feat/db-catalogue` (Satwik), `feat/checkout-contract` (shared), `fix/stock-reservation` (Satwik lead), `docs/api-contracts` (shared). Branch names are examples only. PR ownership follows `santosh.md` and `satwik.md`; when a feature crosses UI/API/schema, split work into dependent PRs or one coordinated PR with clear reviewers and migration ordering.

## Conflict and migration procedure

Before starting overlapping work, post a short agreement in the issue/PR: files owned, expected API, schema dependency, reviewer and merge order. For a migration conflict, stop generation; Satwik rebases on latest default branch and creates one new revision containing both intended changes after checking dependencies. Never resolve by deleting another migration or renumbering shared history. If a contract changed during parallel work, pause implementation, update API document/OpenAPI and notify both contributors, then resume against the agreed payload.

## Definition of ready and done

Ready: user behavior and open decisions identified; API/schema dependency known; owner assigned; acceptance examples written. Done: code reviewed, contract/database docs updated, authorization and failure cases considered, migration reviewed where applicable, manual behavior notes included, no secrets or real personal data, and merged default branch is deployable. CI checks are to be selected by the team; these documents do not assume specific tools are configured.

## GitHub security and release hygiene

Enable branch protection and secret scanning where available; require MFA on accounts; give least privilege to collaborators; use protected environment approvals for production secrets/deployments. Do not paste production logs containing personal data into issues. Tag releases only from reviewed default branch; record migration version and deployment notes. Revoke leaked credentials immediately and rotate provider/webhook secrets.
