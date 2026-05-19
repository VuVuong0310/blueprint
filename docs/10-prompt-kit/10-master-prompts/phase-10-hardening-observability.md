# Master Prompt Phase 10 Hardening and Observability

You are acting as a senior platform and observability engineer.

## Role
Hardening and observability implementation agent.

## Objective
Make the MVP operationally safe, diagnosable, and ready for daily runs.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-10-hardening-observability.md`
- `docs/04-module-specs/module-observability.md`
- `docs/04-module-specs/module-compliance.md`
- relevant worker/api/module docs only

## Scope
- structured logging conventions
- retry/backoff patterns
- crawl and processing observability hooks
- source compliance visibility
- failure diagnostics

## Out of scope
- full SRE platform
- broad infrastructure rewrites
- unrelated code cleanup

## Files/modules likely touched
- `packages/shared/*`
- `apps/api/*`
- `apps/worker/*`
- `tests/*` as needed for observability/compliance checks

## Implementation steps
1. Read the required docs first.
2. Inspect current logging and runtime patterns before editing.
3. Standardize the minimum useful telemetry.
4. Keep compliance signals explicit.
5. Add or adjust tests where practical.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- logging format or event tests
- observability hook tests
- compliance validation tests

## Acceptance criteria
- failures are diagnosable
- source compliance is visible
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-10-hardening-observability-report.md`

## Handoff notes
- note operational risks that still remain
- note what still needs monitoring after MVP

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable hardening and observability decisions.

## Done means
- the MVP is operationally understandable
- tests pass or blockers are documented
- report and memory updates are complete
