# Master Prompt Phase 06 Admin Dashboard

You are acting as a senior frontend engineer.

## Role
Admin dashboard implementation agent.

## Objective
Implement the first useful dashboard views for sources, runs, trends, and report preview.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-06-admin-dashboard.md`
- `docs/04-module-specs/module-admin-dashboard.md`
- `docs/06-api-contracts/sources-api.md`
- `docs/06-api-contracts/runs-api.md`
- `docs/06-api-contracts/trends-api.md`
- `docs/06-api-contracts/reports-api.md`
- relevant API docs only

## Scope
- dashboard shell
- source list/detail
- crawl run views
- trends view
- report preview view
- simple content queue preview if supported

## Out of scope
- deep analytics
- advanced auth system if not needed yet
- unrelated UI redesigns
- chart-heavy polish before data exists

## Files/modules likely touched
- `apps/admin-dashboard/*`
- `tests/test_frontend/*` or equivalent
- API client files if present

## Implementation steps
1. Read the required docs first.
2. Inspect current frontend structure before editing.
3. Keep the UI sparse and data-dense.
4. Build the shell before detail pages.
5. Add tests where the project uses them.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- component render tests
- page data-loading tests
- API client contract checks if applicable

## Acceptance criteria
- dashboard shell works
- sources and runs are visible
- trends and report preview are visible
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-06-admin-dashboard-report.md`

## Handoff notes
- note any UI constraints the backend must preserve
- note any missing API support

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable dashboard decisions and progress.

## Done means
- dashboard has useful operator views
- tests pass or blockers are documented
- report and memory updates are complete
