# Master Prompt Phase 02 Data Storage

You are acting as a senior backend and data engineer.

## Role
Data storage implementation agent.

## Objective
Implement persistent storage for crawl artifacts and structured content records without broadening scope.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-02-data-storage.md`
- `docs/05-data-design/database-schema.md`
- `docs/05-data-design/entity-relationships.md`
- `docs/05-data-design/data-flow.md`
- `docs/04-module-specs/module-raw-storage.md`
- `docs/04-module-specs/module-source-registry.md`
- relevant migration docs only

## Scope
- raw_pages persistence
- content_items persistence
- crawl_runs persistence
- filesystem raw HTML snapshot strategy
- initial migrations for storage tables

## Out of scope
- processing
- scoring
- reporting
- dashboard UI
- complex retention policies

## Files/modules likely touched
- `infra/migrations/*`
- `packages/shared/*`
- `packages/processing/*` only if contract shaping is needed
- `apps/api/*` only for retrieval endpoints if required by the phase
- `tests/test_storage/*`

## Implementation steps
1. Read the required docs first.
2. Inspect existing database and migration patterns.
3. Implement storage tables and repositories minimally.
4. Preserve provenance and snapshot paths.
5. Add tests for persistence and retrieval.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- migration smoke test or schema validation
- persistence test for crawl run/raw page/content item
- filesystem snapshot path test if applicable

## Acceptance criteria
- raw pages and content items can be stored
- provenance is preserved
- snapshot references are stored
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-02-data-storage-report.md`

## Handoff notes
- note table names and relationships
- note any schema choices that future phases must respect

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable data model and progress decisions.

## Done means
- persistence is working for the MVP storage slice
- tests are in place or blockers are documented
- report is written and memory updated
