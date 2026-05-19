# BL-004 Implement Scrapling fetcher wrapper and raw snapshot hooks

## Role
Crawler Engineer

## Objective
Wrap page fetching behind a reusable crawler interface and add raw HTML snapshot hooks.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-02-first-source-hackernews.md`
- `docs/03-phase-plan/phase-01-crawler-core.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/04-module-specs/module-raw-storage.md`
- `docs/04-module-specs/module-compliance.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket creates the fetch layer and raw snapshot traceability. Keep fetch, parse, and persistence separate.

## Scope
- Scrapling fetch wrapper
- response metadata output
- raw snapshot reference generation
- rate-limit and compliance-aware contract details

## Out of scope
- parser templates
- scoring/reporting
- dashboard UI
- private/login/paywalled sources

## Files likely touched
- `packages/crawler_core/*`
- `packages/shared/*`
- `tests/test_crawlers/*`
- `tests/test_storage/*` if snapshot hooks are covered there

## Step-by-step implementation plan
1. Inspect existing crawler or network code.
2. Define fetch result and metadata shape.
3. Implement the wrapper around Scrapling.
4. Add raw snapshot reference generation or hook.
5. Add tests with mocked responses.
6. Verify compliance assumptions remain explicit.
7. Write the implementation report.
8. Update `PROJECT_MEMORY.md` with durable crawler decisions.

## Test requirements
- mocked fetch unit test
- snapshot write/read test

## Acceptance criteria
- wrapper can fetch a public page and return metadata
- raw snapshot reference is produced for each crawl attempt
- rate-limit and robots/ToS assumptions are represented in the contract
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-004-implement-scrapling-fetcher-wrapper-and-raw-snapshot-hooks.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable crawler and snapshot decisions.

## Handoff notes
- record fetch contract and snapshot path assumptions
- note any limits on source coverage

## Stop conditions
Stop if the fetch wrapper would require unsafe crawling behavior or if raw snapshot storage is not ready.
