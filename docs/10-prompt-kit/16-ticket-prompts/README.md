# Ticket Prompts Index

## Recommended execution order
1. `BL-001` Create repo skeleton and baseline local stack
2. `BL-002` Bootstrap Alembic migration skeleton
3. `BL-003` Define source registry and compliance contract
4. `BL-004` Implement Scrapling fetcher wrapper and raw snapshot hooks
5. `BL-005` Add parser template system for first source
6. `BL-006` Implement first-source test crawl command
7. `BL-007` Persist crawl runs, raw pages, and content items
8. `BL-008` Build canonical normalization and dedupe pipeline
9. `BL-009` Add keyword extraction and cluster-ready outputs
10. `BL-010` Implement scoring formula and evidence ranking
11. `BL-011` Expose trends API for ranked recommendations
12. `BL-012` Generate Markdown daily report and report preview API
13. `BL-013` Add Slack delivery adapter for reports
14. `BL-014` Build dashboard shell and sources views
15. `BL-015` Add report preview UI
16. `BL-016` Create content queue MVP
17. `BL-017` Add source compliance and operational observability guardrails

## Dependency map
- `BL-002` depends on `BL-001`
- `BL-004` depends on `BL-003`
- `BL-005` depends on `BL-004`
- `BL-006` depends on `BL-004` and `BL-005`
- `BL-007` depends on `BL-004` and `BL-005`
- `BL-008` depends on `BL-007`
- `BL-009` depends on `BL-008`
- `BL-010` depends on `BL-008` and `BL-009`
- `BL-011` depends on `BL-010`
- `BL-012` depends on `BL-010` and `BL-011`
- `BL-013` depends on `BL-012`
- `BL-014` depends on `BL-001` and `BL-007`
- `BL-015` depends on `BL-012` and `BL-014`
- `BL-016` depends on `BL-010` and `BL-012`
- `BL-017` depends on `BL-003`, `BL-006`, `BL-007`, and `BL-012`

## Safe parallel groups
- Documentation-only prompt authoring can run in parallel with implementation in unrelated areas.
- `BL-014` and `BL-015` can run after API and report contracts are stable, but not at the same time if they share dashboard files.
- `BL-013` and `BL-016` are sequential because queueing depends on report outputs.
- `BL-008` and `BL-009` should be sequential because keyword output feeds cluster-ready shaping.
- `BL-014` may overlap with `BL-017` only if dashboard and observability files do not overlap.

## Review prompt to run after each group
- Foundation and infrastructure group: `docs/10-prompt-kit/13-review-prompts/review-full-mvp-readiness.md` or a dedicated foundation review if available.
- Crawler group: `docs/10-prompt-kit/13-review-prompts/review-crawler-core.md`
- Storage group: `docs/10-prompt-kit/13-review-prompts/review-data-storage.md`
- Processing group: `docs/10-prompt-kit/13-review-prompts/review-processing.md`
- Scoring group: `docs/10-prompt-kit/13-review-prompts/review-trend-scoring.md`
- Reporting and integrations group: `docs/10-prompt-kit/13-review-prompts/review-reporting.md`
- Dashboard group: `docs/10-prompt-kit/13-review-prompts/review-admin-dashboard.md`
- Security/compliance group: `docs/10-prompt-kit/13-review-prompts/review-security-compliance.md`

## Usage
Each ticket prompt in this folder is copy-paste ready for one implementation session. Read the prompt, implement only that ticket, then write the required report and update memory if instructed.
