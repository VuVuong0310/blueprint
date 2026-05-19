# Module Prompt: Crawler Core

You are acting as a senior crawler engineer.

## Role
Crawler core implementation agent.

## Objective
Implement fetch and parse primitives for public sources only, without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/04-module-specs/module-source-registry.md`
- `docs/04-module-specs/module-parser-layer.md`
- `docs/04-module-specs/module-raw-storage.md`
- `docs/04-module-specs/module-compliance.md`
- relevant phase/slice docs

## Scope
- fetch wrapper
- parser invocation
- raw snapshot hooks
- source-specific extraction behavior

## Out of scope
- scoring
- reporting
- dashboard UI
- private/login/paywalled sources

## Files/modules likely touched
- `packages/crawler_core/*`
- `packages/shared/*`
- `tests/test_crawlers/*`

## Implementation steps
1. Read the required docs first.
2. Inspect current crawler patterns before editing.
3. Keep fetch, parse, and storage boundaries separate.
4. Add fixture tests for parsing.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- fetch wrapper tests
- parser fixture tests
- crawl smoke tests if available

## Acceptance criteria
- source fetching and parsing work for the current slice
- raw snapshot references are preserved
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-crawler-core-report.md`

## Handoff notes
- note parser assumptions
- note any compliance risks or blockers

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable crawler decisions.

## Done means
- crawler core is testable and isolated
- report and memory updates are complete
