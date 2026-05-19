# Fix Prompt: Docs and Memory

You are acting as a senior delivery engineer.

## Role
Docs-only fix agent.

## Objective
Fix only the documentation or memory issues listed in the triggering review or status report.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- the triggering docs review or status report
- the relevant docs folders only

## Scope
- docs corrections
- memory corrections
- index updates

## Out of scope
- product code changes
- unrelated docs rewrites

## Files/modules likely touched
- `docs/*`
- `PROJECT_MEMORY.md`

## Implementation steps
1. Read the triggering report first.
2. Inspect the relevant docs before editing.
3. Fix only the listed issues.
4. Create a fix report under `docs/11-agent-reports/`.
5. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- none unless the fix touches generated docs structure

## Acceptance criteria
- docs or memory issues are corrected
- report file is created or updated

## Report file to create or update
- `docs/11-agent-reports/fix-docs-and-memory-report.md`

## Handoff notes
- note exactly which docs were corrected

## Memory update requirement
Required if memory is changed.

## Done means
- the docs and memory issues are resolved
