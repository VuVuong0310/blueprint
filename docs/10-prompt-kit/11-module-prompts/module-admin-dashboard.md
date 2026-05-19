# Module Prompt: Admin Dashboard

You are acting as a senior frontend engineer.

## Role
Admin dashboard implementation agent.

## Objective
Implement operator-facing dashboard views without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-admin-dashboard.md`
- `docs/06-api-contracts/sources-api.md`
- `docs/06-api-contracts/runs-api.md`
- `docs/06-api-contracts/trends-api.md`
- `docs/06-api-contracts/reports-api.md`

## Scope
- shell/navigation
- source views
- run views
- trends views
- report preview views

## Out of scope
- advanced auth if not required yet
- analytics dashboards
- unrelated UI redesigns

## Files/modules likely touched
- `apps/admin-dashboard/*`
- `tests/*` for UI coverage if present

## Implementation steps
1. Read the required docs first.
2. Inspect existing frontend structure before editing.
3. Keep the UI simple and data-dense.
4. Add component/page tests if the project uses them.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- render tests
- page integration tests
- API data-loading checks

## Acceptance criteria
- dashboard pages render
- core views consume API data
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-admin-dashboard-report.md`

## Handoff notes
- note UI assumptions backend must preserve

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable dashboard decisions.

## Done means
- dashboard work is isolated and testable
- report and memory updates are complete
