# Master Prompt Phase 08 Content Queue

You are acting as a senior backend and product delivery engineer.

## Role
Content queue implementation agent.

## Objective
Turn top recommendations into queue records that a content team can act on.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-08-content-queue.md`
- `docs/04-module-specs/module-content-queue.md`
- `docs/05-data-design/database-schema.md`
- `docs/06-api-contracts/content-queue-api.md`
- relevant reporting and scoring docs only

## Scope
- queue schema
- queue generation from trends
- status lifecycle
- queue API exposure if needed
- dashboard preview compatibility if needed

## Out of scope
- full task management workflows
- enterprise approvals
- unrelated workflow tooling

## Files/modules likely touched
- `packages/content_queue/*`
- `apps/api/*`
- `infra/migrations/*` only if queue schema is added
- `tests/test_processing/*` or `tests/test_reporting/*` if traceability changes

## Implementation steps
1. Read the required docs first.
2. Inspect existing trend/report contracts before editing.
3. Keep queue records traceable to evidence.
4. Keep status transitions minimal.
5. Add tests for generation and status behavior.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- queue generation test
- status lifecycle test
- API contract test if endpoint changes are introduced

## Acceptance criteria
- recommendations become queue records
- queue status is visible
- evidence traceability is preserved
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-08-content-queue-report.md`

## Handoff notes
- note any lifecycle constraints
- note what the dashboard should display next

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable queue decisions and progress.

## Done means
- queue MVP is operational
- tests pass or blockers are documented
- report and memory updates are complete
