# GitHub Collaboration Guide

## Repository baseline

The monorepo is already in main. Work in the shared Annapurna repository with frontend/, backend/, docs/, .github/workflows/, README.md and SPEC.md at the root. PR #5 merged this structure as commit 728a2ab. Do not create a second repository/project structure or repeat the migration.

A frontend CI workflow exists at .github/workflows/frontend-ci.yml. It runs npm ci and npm run build from frontend/ on pull requests targeting main. The backend tests are not currently part of this CI workflow; do not claim they run automatically unless a workflow is added and verified.

## Daily workflow

1. Make sure local main is synchronized with origin/main before starting a feature.
2. Create a focused branch from main, such as feat/catalogue-api, feat/cart-ui, or fix/stock-race.
3. Keep one coherent feature/work package on the branch. Avoid unrelated formatting churn and avoid editing the other person's owned files without coordination.
4. Commit meaningful, reviewable changes. Never include real secrets, local .env files, database dumps, or real customer/payment data.
5. Open a PR into main once the package is complete enough for review. Include outcome, ownership/paths, contract/schema changes, migration notes, exact verification and remaining decisions.
6. Review behavior, security, API compatibility, schema/migration impact, and shared-file ownership.
7. Address review feedback on the same branch. Merge only when the required checks pass and the review is complete. Then update local main before starting the next branch.

Santosh owns frontend and assigned API route/service modules. Satwik owns database foundation, schema/models, migrations and transaction-critical persistence. Exact backend file ownership is declared per feature package. Both coordinate contracts; never have two branches independently create competing Alembic revisions.

## PR sizing and parallel work

Use feature-sized PRs, not a PR for every tiny task. For work crossing UI/API/schema, agree a fixture and file owners first. The database/schema owner can deliver persistence while the frontend owner builds against that fixture; state dependencies and merge order in PR descriptions. Keep dependent work on feature branches rather than introducing a separate permanent review folder.

## Pull request checklist

- [ ] Explains delivered behavior and out-of-scope behavior.
- [ ] Lists author, reviewer, exact paths, and dependent PRs.
- [ ] Links updated API contract/OpenAPI fixture and database/migration notes.
- [ ] Lists exact commands run and their actual results.
- [ ] Includes UI screenshots or manual verification notes when useful.
- [ ] Records confirmed decisions, open items, deployment/configuration changes, and rollback considerations.
- [ ] Contains no secrets, real customer data, or production credentials.

## Conflict prevention and migrations

Before overlapping work, write down owned paths, expected API/schema, dependencies, reviewer and merge order. If a contract changes, update the shared contract and fixture first, then notify both contributors. For a migration conflict, stop competing edits; Satwik owns the canonical migration sequence. Never delete another migration or rewrite a migration that has already merged/shared. Review generated SQL, test empty install and upgrade path, and document data-risk/forward-fix.

## Security and release hygiene

Use named accounts, MFA and least privilege where available. Enable branch protection, secret scanning and protected deployment environments where repository/account settings permit; these are recommendations, not verified settings. Secrets belong in protected deployment configuration. Do not paste logs with private customer data into PRs/issues. Deploy only from reviewed main/releases, not a feature branch. Revoke and rotate a leaked credential immediately.

## Branch naming examples

- feat/catalogue-persistence — Satwik lead
- feat/catalogue-ui — Santosh lead
- feat/checkout-contract — shared contract work
- fix/stock-reservation — Satwik lead, coordinate API consumer impact
- docs/source-of-truth-alignment — documentation-only coordination

Names are examples, not reserved branches. After merge, delete a branch only when no one needs it and the PR is confirmed merged.
