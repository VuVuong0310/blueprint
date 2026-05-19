# Slice Status

## Purpose
Summarize MVP slice progress in one place.

| Slice | Status | Depends On | Notes |
|---|---|---|---|
| Slice 01 Foundation Healthcheck | planned | none | Foundation and local infra. |
| Slice 02 First Source Hacker News | planned | Slice 01 | First end-to-end crawl. |
| Slice 03 Store Content Items | planned | Slice 02 | Persistence and provenance. |
| Slice 04 Basic Processing | planned | Slice 03 | Normalize and dedupe. |
| Slice 05 Trend Score | planned | Slice 04 | Rank clusters and evidence. |
| Slice 06 Markdown Report | planned | Slice 05 | Daily recommendation report. |
| Slice 07 Slack Report | planned | Slice 06 | Delivery channel. |
| Slice 08 Admin Source UI | planned | source API | Source management view. |
| Slice 09 Report Preview UI | planned | Slice 06 | Preview the report in dashboard. |
| Slice 10 Content Queue MVP | planned | Slice 05 and Slice 06 | Queue top recommendations. |

## Update rules
- Keep statuses aligned to actual implementation progress.
- Add short notes when a slice is blocked or complete.
