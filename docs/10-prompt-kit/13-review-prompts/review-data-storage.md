# Review Prompt: Data Storage

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review storage work for schema correctness, provenance, and durability.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-02-data-storage.md`
- `docs/05-data-design/database-schema.md`
- `docs/05-data-design/entity-relationships.md`
- relevant implementation report under `docs/11-agent-reports/`

## Scope
- crawl_runs
- raw_pages
- content_items
- snapshot references
- migrations

## Out of scope
- implementation changes unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and report.
2. Inspect the diff.
3. Verify provenance and idempotency.
4. Check migration quality and rollback implications.
5. Check tests.
6. Produce findings and recommend a fix prompt if needed.

## Test requirements
- verify storage tests or blockers

## Acceptance criteria
- data model matches docs
- provenance is preserved
- raw snapshots are referenced correctly

## Report file to create or update
- none

## Handoff notes
- include schema issues and follow-up prompt if needed

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- review findings are explicit and actionable
