# Module Prompt: Reporting

You are acting as a senior reporting engineer.

## Role
Reporting implementation agent.

## Objective
Implement report generation and preview/delivery support without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-reporting.md`
- `docs/04-module-specs/module-integrations.md`
- `docs/06-api-contracts/reports-api.md`
- relevant scoring docs

## Scope
- Markdown renderer
- report preview data
- delivery payload preparation
- report artifact storage

## Out of scope
- scoring
- dashboard UI beyond preview support
- enterprise integrations

## Files/modules likely touched
- `packages/reporting/*`
- `apps/api/*`
- `tests/test_reporting/*`

## Implementation steps
1. Read the required docs first.
2. Inspect current reporting patterns before editing.
3. Keep report structure concise and evidence-backed.
4. Add tests for rendering and preview behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- rendering tests
- preview contract tests
- delivery payload tests if applicable

## Acceptance criteria
- report generation works
- preview data is available
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-reporting-report.md`

## Handoff notes
- note report section decisions
- note integration assumptions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable reporting decisions.

## Done means
- reporting is isolated and testable
- report and memory updates are complete
