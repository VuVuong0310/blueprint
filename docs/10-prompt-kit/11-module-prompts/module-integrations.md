# Module Prompt: Integrations

You are acting as a senior backend engineer.

## Role
Integrations implementation agent.

## Objective
Implement outbound delivery adapters without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-integrations.md`
- `docs/04-module-specs/module-reporting.md`
- `docs/06-api-contracts/reports-api.md`

## Scope
- Slack delivery
- integration config handling
- delivery status persistence
- adapter boundaries for later channels

## Out of scope
- enterprise integration platform
- unrelated workflow systems
- secrets in repo

## Files/modules likely touched
- `packages/integrations/*` or `packages/reporting/*`
- `apps/api/*` if exposing delivery status
- `tests/*` for delivery tests

## Implementation steps
1. Read the required docs first.
2. Inspect current reporting/integration patterns before editing.
3. Keep delivery logic isolated.
4. Add tests for delivery behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- mocked webhook tests
- delivery persistence tests

## Acceptance criteria
- delivery works or is clearly blocked
- delivery status is persisted
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-integrations-report.md`

## Handoff notes
- note secrets handling and adapter boundaries

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable integration decisions.

## Done means
- integrations are isolated and testable
- report and memory updates are complete
