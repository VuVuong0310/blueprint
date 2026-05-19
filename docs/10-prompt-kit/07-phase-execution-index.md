# Phase Execution Index

## Recommended order
1. Phase 00 Foundation
2. Phase 01 Crawler Core
3. Phase 02 Data Storage
4. Phase 03 Processing Pipeline
5. Phase 04 Trend Scoring
6. Phase 05 Reporting
7. Phase 06 Admin Dashboard
8. Phase 07 Competitor Watcher
9. Phase 08 Content Queue
10. Phase 09 Integrations
11. Phase 10 Hardening and Observability

## Dependency rules
- Foundation must finish before any implementation phase.
- Crawler core must finish before data storage dependent work.
- Processing must finish before scoring.
- Scoring must finish before reporting.
- Reporting must finish before dashboard preview work.
- Hardening should come after the first end-to-end slice is working.

## Prompts to run
- `10-master-prompts/phase-00-foundation.md`
- `10-master-prompts/phase-01-crawler-core.md`
- `10-master-prompts/phase-02-data-storage.md`
- `10-master-prompts/phase-03-processing-pipeline.md`
- `10-master-prompts/phase-04-trend-scoring.md`
- `10-master-prompts/phase-05-reporting.md`
- `10-master-prompts/phase-06-admin-dashboard.md`
- `10-master-prompts/phase-07-competitor-watcher.md`
- `10-master-prompts/phase-08-content-queue.md`
- `10-master-prompts/phase-09-integrations.md`
- `10-master-prompts/phase-10-hardening-observability.md`

## Expected report output
Each phase agent must create a report in `docs/11-agent-reports/` with phase status, files changed, tests run, blockers, and next task.

## Review prompt after each phase
- Run the matching phase review prompt from `13-review-prompts/` after completion.
