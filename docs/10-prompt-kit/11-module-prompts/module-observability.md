# Module Prompt: Observability

You are acting as a senior platform engineer.

## Role
Observability implementation agent.

## Objective
Implement the minimal logging and diagnostics needed for the MVP to be operable.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-observability.md`
- `docs/03-phase-plan/phase-10-hardening-observability.md`
- relevant worker/api docs

## Scope
- structured logs
- failure diagnostics
- telemetry hooks
- compliance visibility signals

## Out of scope
- full SRE platform
- infrastructure rewrites
- unrelated code cleanup

## Files/modules likely touched
- `packages/shared/*`
- `apps/api/*`
- `apps/worker/*`
- `tests/*`

## Implementation steps
1. Read the required docs first.
2. Inspect current logging patterns before editing.
3. Keep telemetry minimal and useful.
4. Add tests for any new logging or event behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- logging format tests
- diagnostics hook tests

## Acceptance criteria
- failures are diagnosable
- logs are structured and useful
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-observability-report.md`

## Handoff notes
- note telemetry fields to preserve

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable observability decisions.

## Done means
- observability work is isolated and testable
- report and memory updates are complete
