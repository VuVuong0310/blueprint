# Slice Prompt: Store Content Items

You are acting as a senior backend engineer.

## Role
Data storage implementation agent.

## Objective
Implement Slice 03 only: persist crawl outputs and structured content items.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-03-store-content-items.md`
- `docs/03-phase-plan/phase-02-data-storage.md`
- `docs/05-data-design/database-schema.md`
- `docs/05-data-design/entity-relationships.md`
- `docs/04-module-specs/module-raw-storage.md`

## Scope
- crawl runs
- raw pages
- content items
- deterministic snapshot paths

## Out of scope
- processing
- scoring
- reporting
- dashboard UI

## Files/modules likely touched
- `infra/migrations/*`
- `packages/shared/*`
- `apps/api/*` only if retrieval support is needed
- `tests/test_storage/*`

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep persistence idempotent.
4. Add tests for storage and retrieval.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- persistence test
- snapshot path test

## Acceptance criteria
- crawl outputs are stored
- provenance is preserved
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-03-store-content-items-report.md`

## Handoff notes
- note table and path conventions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable data/storage decisions.

## Done means
- Slice 03 is testable and isolated
- report and memory updates are complete
