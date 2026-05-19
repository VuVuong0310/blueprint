# Slice Execution Index

## Recommended slice order
1. Slice 01 Foundation Healthcheck
2. Slice 02 First Source Hacker News
3. Slice 03 Store Content Items
4. Slice 04 Basic Processing
5. Slice 05 Trend Score
6. Slice 06 Markdown Report
7. Slice 07 Slack Report
8. Slice 08 Admin Source UI
9. Slice 09 Report Preview UI
10. Slice 10 Content Queue MVP

## Prerequisite slices
- Slice 02 depends on Slice 01.
- Slice 03 depends on Slice 02.
- Slice 04 depends on Slice 03.
- Slice 05 depends on Slice 04.
- Slice 06 depends on Slice 05.
- Slice 07 depends on Slice 06.
- Slice 08 depends on source registry and API basics.
- Slice 09 depends on report generation.
- Slice 10 depends on scoring and reporting.

## Exact prompt paths
- `12-slice-prompts/slice-01-foundation-healthcheck.md`
- `12-slice-prompts/slice-02-first-source-hackernews.md`
- `12-slice-prompts/slice-03-store-content-items.md`
- `12-slice-prompts/slice-04-basic-processing.md`
- `12-slice-prompts/slice-05-trend-score.md`
- `12-slice-prompts/slice-06-markdown-report.md`
- `12-slice-prompts/slice-07-slack-report.md`
- `12-slice-prompts/slice-08-admin-source-ui.md`
- `12-slice-prompts/slice-09-report-preview-ui.md`
- `12-slice-prompts/slice-10-content-queue-mvp.md`

## Expected artifacts
- working healthcheck
- first crawl output
- persisted content items
- normalized and deduped records
- scored trends
- Markdown report
- Slack delivery
- admin source UI
- report preview UI
- queue MVP

## Reviewer prompt after each slice
- Run the matching review prompt from `13-review-prompts/` after each slice.
