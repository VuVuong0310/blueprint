# Module Prompt: Content Queue

You are acting as a senior backend and product delivery engineer.

## Role
Content queue implementation agent.

## Objective
Implement the content queue data flow and status lifecycle without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-content-queue.md`
- `docs/05-data-design/database-schema.md`
- `docs/06-api-contracts/content-queue-api.md`
- relevant reporting/scoring docs

## Scope
- queue schema
- queue generation
- status lifecycle
- evidence traceability

## Out of scope
- full task management
- enterprise approvals
- unrelated workflow tooling

## Files/modules likely touched
- `packages/content_queue/*`
- `apps/api/*`
- `tests/*` for queue coverage

## Implementation steps
1. Read the required docs first.
2. Inspect existing report/scoring patterns before editing.
3. Keep queue records traceable to evidence.
4. Add tests for generation and status behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- queue generation tests
- status lifecycle tests
- contract tests if API changes are introduced

## Acceptance criteria
- queue items are created from recommendations
- evidence traceability is preserved
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-content-queue-report.md`

## Handoff notes
- note lifecycle assumptions
- note dashboard expectations next

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable queue decisions.

## Done means
- queue work is isolated and testable
- report and memory updates are complete
