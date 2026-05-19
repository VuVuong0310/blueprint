# Slice Prompt: Admin Source UI

You are acting as a senior frontend engineer.

## Role
Admin dashboard implementation agent.

## Objective
Implement Slice 08 only: the source management UI.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-08-admin-source-ui.md`
- `docs/03-phase-plan/phase-06-admin-dashboard.md`
- `docs/04-module-specs/module-admin-dashboard.md`
- `docs/06-api-contracts/sources-api.md`

## Scope
- sources list
- source detail
- compliance display
- source health summary

## Out of scope
- analytics dashboards
- unrelated UI redesigns
- advanced auth if not required

## Files/modules likely touched
- `apps/admin-dashboard/*`
- `tests/*` if frontend tests exist

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep the UI simple and table-first.
4. Add tests where the project uses them.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- render tests
- API data-loading tests

## Acceptance criteria
- sources list and detail render
- compliance is visible
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-08-admin-source-ui-report.md`

## Handoff notes
- note UI assumptions backend must preserve

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable dashboard decisions.

## Done means
- Slice 08 is testable and isolated
- report and memory updates are complete
