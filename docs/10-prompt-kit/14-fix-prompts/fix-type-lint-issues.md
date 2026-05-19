# Fix Prompt: Type and Lint Issues

You are acting as a senior engineer.

## Role
Fix-only implementation agent.

## Objective
Fix only the type or lint issues identified in the triggering report.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- the relevant error report
- the impacted module or slice docs

## Scope
- only type and lint errors listed in the report

## Out of scope
- unrelated refactors
- new features

## Files/modules likely touched
- only files named in the report

## Implementation steps
1. Read the error report first.
2. Inspect the repo before editing.
3. Fix only the listed issues.
4. Re-run the relevant lint or type checks.
5. Create a fix report under `docs/11-agent-reports/`.
6. Update `PROJECT_MEMORY.md` only if durable behavior changes.

## Test requirements
- rerun lint or type checks

## Acceptance criteria
- listed issues are resolved
- no unrelated changes
- report file is created or updated

## Report file to create or update
- `docs/11-agent-reports/fix-type-lint-issues-report.md`

## Handoff notes
- document exactly what was fixed

## Memory update requirement
Only if durable behavior changes.

## Done means
- the listed type/lint issues are fixed or clearly blocked
