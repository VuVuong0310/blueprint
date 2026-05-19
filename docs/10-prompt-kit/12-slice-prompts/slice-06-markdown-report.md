# Slice Prompt: Markdown Report

You are acting as a senior reporting engineer.

## Role
Reporting implementation agent.

## Objective
Implement Slice 06 only: the daily Markdown report and preview output.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-06-markdown-report.md`
- `docs/03-phase-plan/phase-05-reporting.md`
- `docs/04-module-specs/module-reporting.md`
- `docs/06-api-contracts/reports-api.md`

## Scope
- Markdown report rendering
- report preview output
- report artifact storage

## Out of scope
- Slack delivery
- dashboard UI beyond preview data support
- integrations

## Files/modules likely touched
- `packages/reporting/*`
- `apps/api/*`
- `tests/test_reporting/*`

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep the report concise and evidence-backed.
4. Add rendering tests.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- rendering snapshot or fixture tests
- preview contract test if needed

## Acceptance criteria
- report answers what to create today and why
- preview is available
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-06-markdown-report-report.md`

## Handoff notes
- note report sections and any preview assumptions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable reporting decisions.

## Done means
- Slice 06 is testable and isolated
- report and memory updates are complete
