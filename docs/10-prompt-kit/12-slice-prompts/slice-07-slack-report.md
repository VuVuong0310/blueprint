# Slice Prompt: Slack Report

You are acting as a senior reporting engineer.

## Role
Slack delivery implementation agent.

## Objective
Implement Slice 07 only: Slack report delivery.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-07-slack-report.md`
- `docs/03-phase-plan/phase-09-integrations.md`
- `docs/04-module-specs/module-integrations.md`
- `docs/04-module-specs/module-reporting.md`

## Scope
- Slack webhook sender
- delivery status capture
- summary formatting

## Out of scope
- full integration platform
- dashboard UI
- unrelated delivery channels

## Files/modules likely touched
- `packages/reporting/*`
- `tests/test_reporting/*`
- `packages/integrations/*` if present

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep delivery logic isolated.
4. Add webhook tests with mocks.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- mocked webhook test
- delivery status test

## Acceptance criteria
- Slack receives the report summary or a clear blocker exists
- delivery status is stored
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-07-slack-report-report.md`

## Handoff notes
- note secrets handling assumptions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable integration decisions.

## Done means
- Slice 07 is testable and isolated
- report and memory updates are complete
