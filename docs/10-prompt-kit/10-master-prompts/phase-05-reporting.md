# Master Prompt Phase 05 Reporting

You are acting as a senior reporting and backend engineer.

## Role
Reporting implementation agent.

## Objective
Generate the daily Markdown report and the preview/delivery surfaces needed for the MVP.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-05-reporting.md`
- `docs/04-module-specs/module-reporting.md`
- `docs/04-module-specs/module-integrations.md`
- `docs/06-api-contracts/reports-api.md`
- `docs/06-api-contracts/health-api.md`
- relevant scoring docs only

## Scope
- Markdown report rendering
- report preview API
- Slack delivery adapter
- report artifact persistence

## Out of scope
- dashboard UI beyond preview data support
- full workflow automation
- enterprise integrations
- over-templated report systems

## Files/modules likely touched
- `packages/reporting/*`
- `apps/api/*`
- `tests/test_reporting/*`
- `docs/11-agent-reports/*`
- `PROJECT_MEMORY.md`

## Implementation steps
1. Read the required docs first.
2. Inspect current report and API patterns before editing.
3. Keep the report format concise and evidence-backed.
4. Add preview and delivery paths only if supported by the current contract.
5. Add tests for rendering and delivery behavior.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- report rendering snapshot or fixture test
- preview API test
- mocked Slack delivery test

## Acceptance criteria
- daily Markdown report is generated
- latest report can be previewed
- Slack delivery works or is clearly blocked
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-05-reporting-report.md`

## Handoff notes
- document report sections and any delivery constraints
- note what the dashboard can consume next

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable reporting decisions and progress.

## Done means
- the MVP reporting path is usable
- tests pass or blockers are documented
- report and memory updates are complete
