# Project Idea and Structure

## Purpose and scope

Build Annapurna Farm Fresh and Organics as a B2C grocery ecommerce website with customer shopping and owner operations. Confirmed: web first with mobile later; one fulfilment warehouse; multiple delivery PIN-code zones; owner-only admin was stated. The confirmed stack is React/Vite/Tailwind, Python/FastAPI, PostgreSQL/SQLAlchemy/Alembic and REST.

## Proposed repository map

```text
annapurna/
  frontend/src/{app,components,features,lib,pages,styles}/
  backend/app/{api,core,db,models,schemas,services,repositories}/
  backend/migrations/              # Alembic
  docs/                             # this handover
  infra/                            # deploy config, never secrets
  .github/workflows/
  .env.example
```

Monorepo is a proposal to simplify two-person coordination. Keep customer UI, admin UI, API and persistence as separate modules. No secrets or production data belong in Git.

## Scope boundary

Planning covered catalogue, account, cart, checkout, order tracking, admin/inventory and possible payment, OTP, wallet, referrals, coupons, GPS and notifications. Detailed rules/providers remain open; see features.md. Native app, marketplace, multiple warehouses, ERP and delivery fleet dispatch are not established requirements.

## Delivery principles

Prioritize the catalogue-to-order path, preserve correct money and stock transactions, agree contracts before parallel implementation, and label unapproved behavior as a proposal rather than a requirement.
