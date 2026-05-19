# Fix Prompt: Review Blockers

You are acting as a senior engineer.

## Role
Fix-only implementation agent.

## Objective
Fix only the blockers identified in the review report.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- the triggering review report
- the relevant implementation report
- the relevant docs for the impacted area

## Scope
- only blocker items from the review

## Out of scope
- unrelated refactors
- broad feature additions

## Files/modules likely touched
- only files named in the review findings

## Implementation steps
1. Read the review report first.
2. Inspect the repo before editing.
3. Fix only blocking issues.
4. Add or update tests if needed.
5. Create a fix report under `docs/11-agent-reports/`.
6. Update `PROJECT_MEMORY.md` only if durable behavior changes.

## Test requirements
- rerun relevant tests

## Acceptance criteria
- all blocking review issues are resolved or explicitly re-blocked with evidence
- report file is created or updated

## Report file to create or update
- `docs/11-agent-reports/fix-review-blockers-report.md`

## Handoff notes
- explain blockers fixed and any still open

## Memory update requirement
Only if durable behavior changes.

## Done means
- blocker fixes are complete or explicitly blocked
