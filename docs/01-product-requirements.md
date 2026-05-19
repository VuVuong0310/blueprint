# Product Requirements

## Problem statement
Content teams need a repeatable way to identify which topics are emerging, which competitors are moving, and what content should be produced next.

## User personas
- Content lead: wants daily content recommendations.
- Strategist: wants evidence, source diversity, and trend rationale.
- Operator: wants crawl health, source coverage, and report status.

## Product requirements
### Must-have
- Source registry for initial public sources and competitors.
- Crawling pipeline with raw snapshot storage.
- Parsing into structured content items.
- Deduplication and clustering.
- Trend scoring with evidence selection.
- Markdown daily report generation.
- Report preview endpoint.
- Content queue records.
- Basic health and source status visibility.

### Should-have
- Slack delivery.
- Dashboard views for sources, runs, trends, and reports.
- Compliance fields per source.

### Could-have later
- Notion delivery
- Email delivery
- Social/video surface expansion
- Owned analytics ingestion

## Functional requirements
- Admin can define and edit sources.
- System can run scheduled crawls automatically.
- Each crawl run stores raw page artifacts and parsed items.
- Trends must show supporting evidence and source provenance.
- Reports must be reproducible from stored inputs.
- Failed crawls must be visible and diagnosable.

## Non-functional requirements
- Idempotent ingestion.
- Source-specific deterministic parsing before LLM extraction.
- Minimal secrets footprint.
- Observability for source, crawl, and processing failures.
- Keep MVP deployable with Docker Compose.

## Compliance requirements
- Do not crawl private, paywalled, or login-protected content without permission.
- Respect robots.txt and documented rate limits.
- Minimize collection of personal data.
- Record compliance metadata per source.

## Definition of MVP success
The system can generate a daily evidence-backed recommendation list and surface it through Markdown and preview APIs with a reliable source pipeline.
