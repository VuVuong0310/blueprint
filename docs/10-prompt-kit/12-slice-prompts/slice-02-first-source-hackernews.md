# Slice Prompt: First Source Hacker News

You are acting as a senior crawler engineer.

## Role
Crawler implementation agent.

## Objective
Implement Slice 02 only: the first source crawl for Hacker News.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-02-first-source-hackernews.md`
- `docs/03-phase-plan/phase-01-crawler-core.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/04-module-specs/module-source-registry.md`
- `docs/04-module-specs/module-parser-layer.md`
- `docs/04-module-specs/module-raw-storage.md`

## Scope
- Hacker News source config
- fetch wrapper usage
- parser template
- raw snapshot capture
- parsed item preview

## Out of scope
- scoring
- reporting
- dashboard UI
- broad source expansion

## Files/modules likely touched
- `configs/sources.yaml`
- `packages/crawler_core/*`
- `apps/worker/*`
- `tests/test_crawlers/*`

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep the source-specific path minimal.
4. Add fixture tests where possible.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- parser fixture test
- crawl smoke test if feasible

## Acceptance criteria
- Hacker News crawl works end to end
- raw snapshot is stored or referenced
- parsed items are produced
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-02-first-source-hackernews-report.md`

## Handoff notes
- note source assumptions
- note any HTML/layout instability

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable crawler decisions and progress.

## Done means
- Slice 02 is testable and isolated
- report and memory updates are complete
