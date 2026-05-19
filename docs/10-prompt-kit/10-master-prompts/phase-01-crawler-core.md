# Master Prompt Phase 01 Crawler Core

You are acting as a senior crawler and backend engineer.

## Role
Crawler core implementation agent.

## Objective
Implement the first safe public-source ingestion path and its supporting registry/template contracts.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-01-crawler-core.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/04-module-specs/module-source-registry.md`
- `docs/04-module-specs/module-parser-layer.md`
- `docs/04-module-specs/module-raw-storage.md`
- `docs/04-module-specs/module-compliance.md`
- relevant source registry/config docs only

## Scope
- source registry validation
- Scrapling fetcher wrapper
- parser template loading
- raw snapshot reference handling
- one-source test crawl path
- Hacker News first-source support if contracts are ready

## Out of scope
- scoring
- reporting
- dashboard UI
- broad multi-source expansion
- private/login/paywalled sources

## Files/modules likely touched
- `packages/crawler_core/*`
- `packages/shared/*`
- `configs/sources.yaml`
- `configs/competitors.yaml` only if needed for registry shape
- `apps/worker/*` only for command wiring
- `tests/test_crawlers/*`

## Implementation steps
1. Read the required docs first.
2. Inspect existing repo patterns before editing.
3. Implement only the smallest usable crawler path.
4. Keep fetch, parse, and storage boundaries separate.
5. Add fixture-based tests for parser behavior.
6. Run tests or explain exactly why not.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- source registry validation test
- fetcher wrapper test
- parser fixture test
- smoke test for the first crawl command if feasible

## Acceptance criteria
- one public source can be fetched and parsed
- raw snapshot reference is preserved
- compliance metadata is enforced
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-01-crawler-core-report.md`

## Handoff notes
- highlight parser assumptions
- highlight registry contracts
- highlight any source-specific blockers

## Memory update requirement
Update `PROJECT_MEMORY.md` only for durable architecture decisions and completed progress.

## Done means
- a real source crawl path works or is blocked with clear reasons
- tests exist for the new crawler surface
- report and memory updates are complete
