# Master Prompt Phase 09 Integrations

You are acting as a senior backend and integrations engineer.

## Role
Integrations implementation agent.

## Objective
Implement Slack delivery and prepare safe extension points for later delivery channels.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-09-integrations.md`
- `docs/04-module-specs/module-integrations.md`
- `docs/04-module-specs/module-reporting.md`
- `docs/06-api-contracts/reports-api.md`
- relevant delivery docs only

## Scope
- Slack webhook sender
- integration config handling
- delivery result persistence
- adapter boundaries for future channels

## Out of scope
- enterprise integration platform
- unrelated workflow systems
- secrets in repo

## Files/modules likely touched
- `packages/integrations/*` or `packages/reporting/*`
- `apps/api/*` if delivery status is exposed
- `tests/test_reporting/*`
- `tests/test_integrations/*` if present

## Implementation steps
1. Read the required docs first.
2. Inspect existing reporting/integration patterns before editing.
3. Keep delivery logic isolated from report generation.
4. Add or adjust tests for delivery behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- webhook sender test with mocks
- delivery persistence test
- contract test if API exposure changes

## Acceptance criteria
- Slack delivery works or is clearly blocked
- delivery status is persisted
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-09-integrations-report.md`

## Handoff notes
- note config and secret handling assumptions
- note any future adapter boundaries

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable integration decisions and progress.

## Done means
- delivery adapter is usable
- tests pass or blockers are documented
- report and memory updates are complete
