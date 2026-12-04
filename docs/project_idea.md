# Project Idea and Repository Structure

## Purpose

Annapurna Farm Fresh & Organics is planned as a web-first B2C grocery ecommerce service with a customer storefront and owner-facing operations. The planning record describes one fulfillment warehouse, multiple PIN-code delivery areas, and an owner-only admin. A future mobile experience is possible but not part of the current web baseline.

## Confirmed planning stack

- Frontend: React, Vite, TypeScript, Tailwind CSS.
- Backend: Python and FastAPI.
- Data: PostgreSQL, SQLAlchemy, Alembic.
- Integration: REST over HTTP(S).

This stack description records the selected direction; it does not mean every business module has been implemented.

## Current repository layout

The repository is a monorepo, now established in main by merged PR #5 (merge commit 728a2ab):

    .github/workflows/frontend-ci.yml   Frontend install/build CI
    backend/
      app/api/                          Current HTTP routes (health only)
      app/core/                         Settings/configuration
      app/db/                           SQLAlchemy base, engine and sessions
      migrations/                       Alembic environment and revisions
      tests/                            Backend foundation tests
      pyproject.toml, alembic.ini, README.md
    docs/                               Handover, contracts, schema and workflow
    frontend/
      public/                           Static frontend assets
      src/                              React application and API boundary
      package.json, vite.config.ts
    README.md
    SPEC.md

Use the actual directories already in the repository. The modular subdirectories described in backend.md are target proposals; do not create every planned module in advance. There is no approved infra/ directory or root .env.example in the current baseline. Frontend and backend environment templates live in their respective directories.

## Current product scope

The repository currently contains the clickable storefront/admin demo and a backend foundation. The demo's localStorage state is not production persistence. Catalogue, accounts, cart, checkout, order tracking, inventory, admin operations, payments, OTP, wallet, referrals, coupons, GPS and notifications are planning features with varying approval status; use features.md to see what remains open. The only backend route presently implemented is GET /health at the root path.

## Out of scope unless later approved

A native mobile app, marketplace, multiple warehouses, ERP, and delivery-fleet dispatch are not established requirements. Do not build them from implication.

## Delivery principles

Work from shared main, deliver feature-sized PRs, agree contracts before parallel interface work, and distinguish current code from target design. Preserve money, inventory, authorization and privacy invariants. Do not turn a design recommendation, example provider, or demo setting into a client decision.
