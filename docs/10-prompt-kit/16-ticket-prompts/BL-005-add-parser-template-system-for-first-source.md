# BL-005 Add parser template system for first source

## Role
Crawler Engineer

## Objective
Create source-specific parser templates so Hacker News can be parsed deterministically from saved HTML.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-02-first-source-hackernews.md`
- `docs/03-phase-plan/phase-01-crawler-core.md`
- `docs/04-module-specs/module-parser-layer.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket turns saved HTML into structured content items using source-specific deterministic parsing.

## Scope
- parser template structure
- Hacker News parser
- parsed field output
- parser failure visibility

## Out of scope
- generic ML extraction
- scoring/reporting
- dashboard UI
- broad source expansion

## Files likely touched
- `packages/crawler_core/*`
- `tests/test_crawlers/*`

## Step-by-step implementation plan
1. Inspect the fetch output contract from BL-004.
2. Define the parser template interface.
3. Implement the first source parser.
4. Add fixture-based tests using saved HTML.
5. Make parser failures explicit.
6. Write the implementation report.
7. Update `PROJECT_MEMORY.md` with durable parser decisions.

## Test requirements
- fixture-based parser test
- parser failure test

## Acceptance criteria
- parser extracts structured fields from a fixture HTML snapshot
- parser behavior is source-specific and testable
- parser failures are visible
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-005-add-parser-template-system-for-first-source.md`

## Required memory update
Update `PROJECT_MEMORY.md` only with durable parser contract decisions.

## Handoff notes
- note parser assumptions and source-specific selectors
- note any HTML structure fragility

## Stop conditions
Stop if the fetch output contract is not stable or if the parser would need broad generic extraction.
