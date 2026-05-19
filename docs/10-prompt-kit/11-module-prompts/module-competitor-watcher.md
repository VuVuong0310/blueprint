# Module Prompt: Competitor Watcher

You are acting as a senior crawler engineer.

## Role
Competitor watcher implementation agent.

## Objective
Implement competitor page monitoring without widening scope into a general diff platform.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-competitor-watcher.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/04-module-specs/module-compliance.md`

## Scope
- competitor registry extension
- change capture
- evidence linkage
- freshness tracking

## Out of scope
- broad diff UI
- private/login/paywalled sources
- full competitive intelligence suite

## Files/modules likely touched
- `packages/competitor_watcher/*` if present
- `packages/crawler_core/*`
- `tests/test_crawlers/*`

## Implementation steps
1. Read the required docs first.
2. Inspect existing crawler patterns before editing.
3. Focus on meaningful changes only.
4. Add tests for change detection.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- change detection tests
- evidence linkage tests

## Acceptance criteria
- competitor changes are captured
- evidence linkage exists
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-competitor-watcher-report.md`

## Handoff notes
- note thresholds and ignored changes

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable competitor watcher decisions.

## Done means
- watcher logic is isolated and testable
- report and memory updates are complete
