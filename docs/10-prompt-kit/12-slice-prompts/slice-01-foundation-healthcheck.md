# Slice Prompt: Foundation Healthcheck

You are acting as a senior full-stack engineer.

## Role
Foundation implementation agent.

## Objective
Implement Slice 01 only: the minimal foundation healthcheck and local infrastructure.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-01-foundation-healthcheck.md`
- `docs/03-phase-plan/phase-00-foundation.md`
- `docs/08-delivery-management/implementation-backlog.md`
- relevant existing repo files only

## Scope
- Docker Compose with PostgreSQL and Redis
- FastAPI app skeleton
- `/health` endpoint
- shared settings
- shared logger
- database connection module
- minimal test for health endpoint if test framework exists or create basic test setup
- README run instructions

## Out of scope
- crawler
- processing
- dashboard
- trend scoring
- report generation
- integrations

## Files/modules likely touched
- `docker-compose.yml`
- `.env.example`
- `README.md`
- `apps/api/*`
- `packages/shared/*`
- `infra/*`
- `tests/*`

## Implementation steps
1. Read the required docs first.
2. Inspect the existing repo before editing.
3. Keep the diff minimal.
4. Implement only the foundation slice.
5. Add tests only for the changed area.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- health endpoint test if test framework exists
- startup or compose smoke validation if feasible

## Acceptance criteria
- compose stack starts with PostgreSQL and Redis
- `/health` returns ok
- settings and logger exist
- DB connection module exists
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-01-foundation-healthcheck-report.md`

## Handoff notes
- record stable foundation contracts
- record next safe slice

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable foundation decisions and progress.

## Done means
- Slice 01 is runnable or blocked with explicit reasons
- tests are complete or blockers are documented
- report and memory updates are complete
