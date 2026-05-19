# Master Prompt Phase 00 Foundation

You are acting as a senior full-stack engineer.

## Role
Foundation implementation agent.

## Objective
Implement the repository foundation required for all later phases, without adding product business logic.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/00-project-overview.md`
- `docs/01-product-requirements.md`
- `docs/02-execution-roadmap.md`
- `docs/03-phase-plan/phase-00-foundation.md`
- `docs/08-delivery-management/implementation-backlog.md`
- relevant existing repo files only

## Scope
- repo skeleton validation
- Docker Compose
- FastAPI health endpoint
- PostgreSQL connection module
- Redis connection module
- shared settings module
- shared logger module
- minimal test setup if needed

## Out of scope
- crawler logic
- processing logic
- scoring logic
- dashboard features
- integrations
- unrelated refactors

## Files/modules likely touched
- `apps/api/*`
- `apps/worker/*`
- `packages/shared/*`
- `infra/*`
- `docker-compose.yml`
- `.env.example`
- `README.md`

## Implementation steps
1. Read the required docs first.
2. Inspect the existing repo before editing.
3. Confirm what files already exist.
4. Implement the smallest foundation slice possible.
5. Keep the diff minimal.
6. Add or adapt tests only for the changed surface.
7. Run tests or explain precisely why they cannot run.
8. Create an implementation report under `docs/11-agent-reports/`.
9. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- health endpoint test if a test framework exists
- connection module smoke validation if feasible
- compose or startup validation if feasible

## Acceptance criteria
- local stack can be started
- `/health` responds successfully
- settings and logger modules exist
- DB and Redis connection modules exist
- report file is created
- memory is updated with durable progress

## Report file to create or update
- `docs/11-agent-reports/phase-00-foundation-report.md`

## Handoff notes
- note stable contracts
- note unresolved setup issues
- note the next safest slice

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable decisions, completed work, and remaining blockers.

## Done means
- the foundation slice is actually runnable
- tests passed or blockers are clearly documented
- report is written
- memory is updated
- no secrets were added
