# BL-013 Add Slack delivery adapter for reports

## Role
Reporting Engineer

## Objective
Send the report summary to Slack and persist delivery status without blocking report generation.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-07-slack-report.md`
- `docs/03-phase-plan/phase-09-integrations.md`
- `docs/04-module-specs/module-integrations.md`
- `docs/04-module-specs/module-reporting.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket adds the first external delivery path. Failure must not stop report generation.

## Scope
- Slack webhook sender
- delivery result persistence
- failure-tolerant delivery behavior

## Out of scope
- Notion/email
- enterprise integration platform
- secrets in repo
- unrelated workflow changes

## Files likely touched
- `packages/reporting/*`
- `packages/integrations/*` if present
- `apps/api/*` only if delivery status is exposed
- `tests/test_reporting/*`
- `tests/test_integrations/*` if present

## Step-by-step implementation plan
1. Inspect the report output contract from BL-012.
2. Add the Slack adapter and config wiring.
3. Persist success or failure status.
4. Keep report generation independent from delivery failure.
5. Add mocked webhook and persistence tests.
6. Write the implementation report.
7. Update `PROJECT_MEMORY.md` with durable delivery decisions.

## Test requirements
- mocked webhook test
- delivery status persistence test

## Acceptance criteria
- Slack webhook receives a readable report summary
- success or failure is recorded
- report generation still succeeds if Slack fails
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-013-add-slack-delivery-adapter-for-reports.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable integration decisions.

## Handoff notes
- note config and secret handling assumptions
- note what future integrations can reuse

## Stop conditions
Stop if the report contract is not stable or if delivery logic starts to block the reporting pipeline.
