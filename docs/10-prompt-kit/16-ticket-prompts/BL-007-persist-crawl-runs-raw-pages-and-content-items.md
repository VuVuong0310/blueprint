# BL-007 Persist crawl runs, raw pages, and content items

## Role
Backend Architect

## Objective
Store crawl runs, raw pages, and parsed content items in PostgreSQL with filesystem snapshot references.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-03-store-content-items.md`
- `docs/03-phase-plan/phase-02-data-storage.md`
- `docs/05-data-design/database-schema.md`
- `docs/05-data-design/entity-relationships.md`
- `docs/05-data-design/data-flow.md`
- `docs/04-module-specs/module-raw-storage.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket creates the durable store for crawl output and preserves raw HTML debug references.

## Scope
- crawl_runs persistence
- raw_pages persistence
- content_items persistence
- raw snapshot references
- content hashes and provenance fields

## Out of scope
- processing
- scoring
- reporting
- dashboard UI

## Files likely touched
- `infra/migrations/*`
- `packages/shared/*`
- `apps/api/*` only if retrieval support is needed
- `tests/test_storage/*`

## Step-by-step implementation plan
1. Inspect the current crawl output contract.
2. Define or align storage models.
3. Persist crawl runs, raw pages, and content items.
4. Store filesystem snapshot paths and hashes.
5. Add persistence and round-trip tests.
6. Write the implementation report.
7. Update `PROJECT_MEMORY.md` with durable schema decisions.

## Test requirements
- persistence integration test
- snapshot path round-trip test

## Acceptance criteria
- crawl runs are persisted
- raw page records reference snapshot paths
- content items retain source provenance and content hashes
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-007-persist-crawl-runs-raw-pages-and-content-items.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable storage model decisions.

## Handoff notes
- note table names, indexes, and snapshot path conventions
- note what processing will read next

## Stop conditions
Stop if the fetch/parser contract is still unstable or if schema changes would require a broader migration plan.
