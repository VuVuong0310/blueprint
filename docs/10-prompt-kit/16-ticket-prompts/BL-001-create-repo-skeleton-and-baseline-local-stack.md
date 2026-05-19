# BL-001 Create repo skeleton and baseline local stack

## Role
Backend Architect / DevOps

## Objective
Implement the foundation slice only: repo skeleton, local stack, shared config/logging, DB/Redis connectivity, and a health endpoint.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-01-foundation-healthcheck.md`
- `docs/03-phase-plan/phase-00-foundation.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket establishes the minimum runnable foundation for all later work. Keep it minimal and avoid business logic.

## Scope
- canonical repo directories
- `docker-compose.yml` with PostgreSQL and Redis
- FastAPI app skeleton
- `/health` endpoint
- shared settings module
- shared logger module
- DB connection module
- minimal test setup if needed
- README run instructions

## Out of scope
- crawler logic
- processing logic
- scoring
- reporting
- dashboard features
- integrations
- Alembic production tables beyond bootstrap if not required here

## Files likely touched
- `docker-compose.yml`
- `.env.example`
- `README.md`
- `apps/api/*`
- `packages/shared/*`
- `infra/*`
- `tests/*`

## Step-by-step implementation plan
1. Inspect the repo structure and confirm current files.
2. Add or align the foundation directory layout.
3. Wire Compose for Postgres and Redis.
4. Scaffold the API with a `/health` endpoint.
5. Add shared settings and logger helpers.
6. Add a DB connection module.
7. Add a minimal health test if the test framework exists.
8. Update README run instructions.
9. Write the implementation report.
10. Update `PROJECT_MEMORY.md` with durable foundation progress only.

## Test requirements
- health endpoint test
- settings unit test if feasible
- compose startup smoke validation if feasible

## Acceptance criteria
- repo skeleton matches the agreed structure
- `/health` returns ok
- Postgres and Redis start via Docker Compose
- shared settings and logger load cleanly
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-001-create-repo-skeleton-and-baseline-local-stack.md`

## Required memory update
Update `PROJECT_MEMORY.md` with durable foundation decisions and completed work only.

## Handoff notes
- record which foundation contracts are now stable
- note any setup gaps that block later slices
- note what must not be touched by later agents yet

## Stop conditions
Stop if repo ownership is unclear, required docs are missing, or a destructive action would be needed.
