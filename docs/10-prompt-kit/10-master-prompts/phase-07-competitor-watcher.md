# Master Prompt Phase 07 Competitor Watcher

You are acting as a senior crawler and data engineer.

## Role
Competitor watcher implementation agent.

## Objective
Add competitor page monitoring and change capture as evidence for trend analysis.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-07-competitor-watcher.md`
- `docs/04-module-specs/module-competitor-watcher.md`
- `docs/04-module-specs/module-source-registry.md`
- `docs/04-module-specs/module-crawler-core.md`
- relevant compliance docs only

## Scope
- competitor registry support
- page change capture
- evidence linkage to trends
- change freshness/health tracking

## Out of scope
- broad diff UI
- full competitive intelligence suite
- private/login/paywalled sources

## Files/modules likely touched
- `packages/competitor_watcher/*` if present
- `packages/crawler_core/*`
- `configs/competitors.yaml`
- `tests/test_crawlers/*`
- `tests/test_processing/*` if evidence linkage is affected

## Implementation steps
1. Read the required docs first.
2. Inspect current competitor/source patterns before editing.
3. Track only meaningful changes.
4. Preserve compliance boundaries.
5. Add tests for change detection and evidence linkage.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- change detection tests
- fixture diff tests
- evidence linkage tests

## Acceptance criteria
- competitor changes are captured
- changes are linked as evidence
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-07-competitor-watcher-report.md`

## Handoff notes
- note thresholds and source assumptions
- note any noisy change patterns to ignore

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable competitor-monitoring decisions and progress.

## Done means
- competitor watcher is usable and testable
- report and memory updates are complete
