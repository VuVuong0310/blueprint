# BL-002 Bootstrap Alembic migration skeleton

## Role
Backend Architect

## Objective
Add Alembic scaffolding so schema changes can be managed safely later.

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
This ticket sets up migration conventions only. Do not create production tables yet.

## Scope
- Alembic scaffold
- migration folder conventions
- initial revision placeholder if needed
- migration run documentation

## Out of scope
- production schema design
- crawler logic
- processing logic
- dashboard features
- reporting

## Files likely touched
- `infra/migrations/*`
- `README.md`
- `packages/shared/*` if config wiring is needed

## Step-by-step implementation plan
1. Inspect existing migration or DB setup.
2. Add Alembic structure and config.
3. Wire environment settings required for migrations.
4. Add a minimal initial revision placeholder if appropriate.
5. Document migration commands in README.
6. Add a smoke validation if feasible.
7. Write the implementation report.
8. Update `PROJECT_MEMORY.md` only if durable decisions changed.

## Test requirements
- migration dry-run
- startup verification after migration setup if feasible

## Acceptance criteria
- Alembic initializes and runs locally
- migration structure exists
- commands are documented
- report is written
- memory is updated if needed

## Required report path
- `docs/11-agent-reports/BL-002-bootstrap-alembic-migration-skeleton.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable migration decisions.

## Handoff notes
- record migration conventions and any future schema assumptions

## Stop conditions
Stop if DB config is not ready or if the migration setup would require destructive changes.
