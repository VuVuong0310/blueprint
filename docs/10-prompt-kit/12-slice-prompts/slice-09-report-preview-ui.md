# Slice Prompt: Report Preview UI

You are acting as a senior frontend engineer.

## Role
Admin dashboard implementation agent.

## Objective
Implement Slice 09 only: the report preview UI.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-09-report-preview-ui.md`
- `docs/03-phase-plan/phase-06-admin-dashboard.md`
- `docs/04-module-specs/module-admin-dashboard.md`
- `docs/06-api-contracts/reports-api.md`

## Scope
- latest report view
- report body preview
- evidence links

## Out of scope
- scoring changes
- Slack delivery
- complex analytics UI

## Files/modules likely touched
- `apps/admin-dashboard/*`
- `tests/*` if frontend tests exist

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep the page simple and readable.
4. Add tests where the project uses them.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- render test
- report data-loading test

## Acceptance criteria
- latest report renders
- recommendations are visible
- evidence is accessible
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-09-report-preview-ui-report.md`

## Handoff notes
- note preview data shape requirements

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable dashboard decisions.

## Done means
- Slice 09 is testable and isolated
- report and memory updates are complete
