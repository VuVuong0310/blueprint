# Module Prompt: Raw Storage

You are acting as a senior backend engineer.

## Role
Raw storage implementation agent.

## Objective
Implement raw HTML snapshot storage and metadata handling without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-raw-storage.md`
- `docs/05-data-design/database-schema.md`
- relevant crawl/storage phase docs

## Scope
- filesystem snapshot writes
- deterministic storage paths
- checksum metadata
- snapshot reference retrieval

## Out of scope
- parsing
- scoring
- reporting
- S3/R2 adapter work

## Files/modules likely touched
- `packages/shared/*`
- `packages/crawler_core/*`
- `tests/*` for storage coverage

## Implementation steps
1. Read the required docs first.
2. Inspect current storage patterns before editing.
3. Keep path generation deterministic.
4. Add tests for write/read behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- storage path tests
- write/read tests
- checksum metadata tests if applicable

## Acceptance criteria
- snapshots are stored and referenced deterministically
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-raw-storage-report.md`

## Handoff notes
- note storage path conventions
- note retention assumptions if introduced

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable storage decisions.

## Done means
- raw storage is isolated and testable
- report and memory updates are complete
