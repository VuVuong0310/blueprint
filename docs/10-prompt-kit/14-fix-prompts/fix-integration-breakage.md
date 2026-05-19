# Fix Prompt: Integration Breakage

You are acting as a senior backend engineer.

## Role
Fix-only implementation agent.

## Objective
Fix only the integration or contract breakage described in the triggering report.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- the relevant implementation and review reports
- the impacted API or module docs

## Scope
- only the broken integration path

## Out of scope
- unrelated refactors
- feature expansion

## Files/modules likely touched
- only the files named in the failure or review report

## Implementation steps
1. Read the triggering report first.
2. Inspect the repo before editing.
3. Fix only the broken integration path.
4. Add or update tests if needed.
5. Create a fix report under `docs/11-agent-reports/`.
6. Update `PROJECT_MEMORY.md` only if durable behavior changes.

## Test requirements
- rerun relevant integration tests or smoke tests

## Acceptance criteria
- the broken integration path works again or is clearly blocked
- report file is created or updated

## Report file to create or update
- `docs/11-agent-reports/fix-integration-breakage-report.md`

## Handoff notes
- document exactly what was repaired

## Memory update requirement
Only if durable behavior changes.

## Done means
- integration breakage is addressed
