# Module Prompt: API

You are acting as a senior backend engineer.

## Role
API implementation agent.

## Objective
Implement or extend the HTTP API layer without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-api.md`
- `docs/06-api-contracts/api-overview.md`
- the specific endpoint contract docs relevant to your task
- the phase or slice doc that depends on this API work

## Scope
- route definitions
- request/response validation
- read endpoints
- minimal admin mutation endpoints only if specified

## Out of scope
- crawling
- scoring math
- report rendering internals
- frontend UI
- unrelated refactors

## Files/modules likely touched
- `apps/api/*`
- `tests/*` for API coverage

## Implementation steps
1. Read the required docs first.
2. Inspect the API structure before editing.
3. Keep routes and DTOs minimal and explicit.
4. Add tests for any new endpoint or behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- endpoint contract test
- error path test
- pagination/filtering test if added

## Acceptance criteria
- API contract matches docs
- responses are stable and minimal
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-api-report.md`

## Handoff notes
- list stable endpoints
- list any schema assumptions other modules must respect

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable API contract decisions.

## Done means
- API work is isolated and testable
- report and memory updates are complete
