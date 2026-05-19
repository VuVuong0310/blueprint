# Module Prompt: Worker

You are acting as a senior backend engineer.

## Role
Worker implementation agent.

## Objective
Implement the background job execution layer without widening scope.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-worker.md`
- `docs/05-data-design/event-and-job-model.md`
- relevant phase or slice docs

## Scope
- job execution
- scheduled tasks
- job status tracking
- failure handling

## Out of scope
- API business logic
- dashboard UI
- unrelated queue systems

## Files/modules likely touched
- `apps/worker/*`
- `tests/*` for worker coverage

## Implementation steps
1. Read the required docs first.
2. Inspect current worker patterns before editing.
3. Keep job types limited to the current phase or slice.
4. Add tests for new worker behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- worker job tests
- failure path tests
- scheduling smoke tests if applicable

## Acceptance criteria
- jobs execute as documented
- failures are captured
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-worker-report.md`

## Handoff notes
- note current job types
- note any scheduling assumptions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable worker decisions.

## Done means
- worker layer is isolated and testable
- report and memory updates are complete
