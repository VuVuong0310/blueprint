# Slice Prompt: Content Queue MVP

You are acting as a senior backend and product delivery engineer.

## Role
Content queue implementation agent.

## Objective
Implement Slice 10 only: minimal content queue records and visibility.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-10-content-queue-mvp.md`
- `docs/03-phase-plan/phase-08-content-queue.md`
- `docs/04-module-specs/module-content-queue.md`
- `docs/06-api-contracts/content-queue-api.md`

## Scope
- queue item creation
- queue status
- evidence traceability

## Out of scope
- full task management
- enterprise approvals
- unrelated workflow tooling

## Files/modules likely touched
- `packages/content_queue/*`
- `apps/api/*`
- `tests/*`

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep the queue lightweight.
4. Add tests for generation and status behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- queue generation test
- status lifecycle test

## Acceptance criteria
- queue records are created
- evidence traceability is preserved
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-10-content-queue-mvp-report.md`

## Handoff notes
- note lifecycle assumptions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable queue decisions.

## Done means
- Slice 10 is testable and isolated
- report and memory updates are complete
