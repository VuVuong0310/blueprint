# Content Trend OS

## Product Context

Content Trend OS is an intelligence system for content teams.

It collects public trend signals from:
- web/news/blogs
- social/public communities
- competitor websites
- changelogs
- product directories
- search/video surfaces
- owned exports later, such as GSC/GA4/YouTube analytics

It transforms raw web data into:
- trend clusters
- scored evidence
- content recommendations
- daily reports
- content production queue

The core product question is:

> What should the team create today, and why?

## MVP Scope

Build a small but real daily-running MVP.

Initial sources:
- Hacker News
- GitHub Trending
- TechCrunch AI
- The Verge AI
- 3–5 competitor homepages/blogs/changelogs

Initial outputs:
- Markdown report
- Slack report
- Dashboard preview
- Content queue records

Avoid premature SaaS features until the vertical slice works.

## Tech Stack

Backend:
- FastAPI
- PostgreSQL
- SQLAlchemy or SQLModel
- Alembic
- Pydantic settings

Worker:
- Python
- Scrapling
- Redis
- RQ or Celery
- APScheduler initially

Frontend:
- Next.js
- TypeScript
- Tailwind
- shadcn/ui

Storage:
- local filesystem for raw HTML snapshots first
- S3/R2-compatible later

Deployment:
- Docker Compose first

## Repo Structure

content-trend-os/
  apps/
    api/
    worker/
    admin-dashboard/
  packages/
    crawler_core/
    processing/
    reporting/
    shared/
  configs/
    sources.yaml
    niches.yaml
    competitors.yaml
    reports.yaml
  infra/
    migrations/
  tests/

## Engineering Principles

1. Build vertical slices.
2. Keep crawler logic separate from scoring/reporting logic.
3. Prefer deterministic processing before LLM logic.
4. Store raw snapshots for debugging.
5. Make parser templates configurable.
6. Never store secrets in repo.
7. Respect robots.txt, ToS, and rate limits.
8. Prefer RSS/API/sitemap over scraping when available.
9. Add tests for parsers, scoring, and dedupe.
10. Keep admin UI simple until the pipeline produces useful reports.

## Token Efficiency Rules

When working:
- Read only relevant files.
- Use PROJECT_MEMORY.md before scanning the full repo.
- Summarize decisions instead of repeating long context.
- Do not reprint large files unless asked.
- Prefer concise plans and diffs.
- Update memory after each milestone.
- Do not regenerate unchanged architecture.

## Safety and Compliance

Crawler sources must include:
- public source confirmation
- robots.txt reviewed
- ToS reviewed
- no login/private data
- no paywall bypass
- rate limit configured
- personal data minimization

Do not implement scraping that bypasses login, paywalls, or access controls.

## Implementation Order

1. Foundation
2. Crawler core
3. Processing
4. Scoring
5. Reporting
6. Admin UI
7. Competitor watcher
8. Content queue
9. Hardening

## Definition of Done for MVP

- Admin can add/edit source.
- Admin can test crawl and preview items.
- Crawler runs automatically.
- At least 10 sources work reliably.
- Raw pages and content items are stored.
- Trends are clustered and scored.
- Report is generated and sent.
- Content ideas enter queue.
- Source health is visible.
- Compliance checklist exists per source.
