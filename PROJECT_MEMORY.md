# Project Memory

## Current Project State

Status: foundation slice implemented for local healthcheck and base service wiring.

## Durable Architecture Decisions
- Backend API: FastAPI.
- Worker/crawler: Python + Scrapling.
- Database: PostgreSQL.
- Queue/cache: Redis.
- Scheduler: APScheduler first; Celery Beat later if needed.
- Frontend: Next.js + Tailwind + shadcn/ui.
- Report output: Markdown first, Slack second.
- Raw HTML snapshots are required for crawler debugging.
- LLM is used for insight generation, not as the first source of truth for scoring.
- Foundation slice uses `pydantic-settings` for environment loading.
- Foundation slice uses a minimal shared logger and SQLAlchemy engine helper.

## MVP Vertical Slice

Source config
→ crawl Hacker News
→ parse items
→ store raw_pages/content_items
→ normalize/dedupe
→ cluster/score
→ render Markdown report
→ preview via API/dashboard

## Important Constraints

- Do not overbuild multi-tenant SaaS yet.
- Do not build complex dashboard before useful daily report exists.
- Do not store secrets.
- Do not scrape private/login/paywalled data.
- Prefer source-specific deterministic parsers before LLM extraction.

## Open Questions

- Use SQLAlchemy or SQLModel?
- Use RQ or Celery for MVP?
- Which first niche: ai_content_marketing?
- Which Slack/Notion integration priority?
- Which competitor list should be seeded first?

## Docs created
- `docs/00-project-overview.md`
- `docs/01-product-requirements.md`
- `docs/02-execution-roadmap.md`
- `docs/03-phase-plan/*`
- `docs/04-module-specs/*`
- `docs/05-data-design/*`
- `docs/06-api-contracts/*`
- `docs/07-agent-task-breakdown/*`
- `docs/08-delivery-management/*`
- `docs/09-mvp-slices/*`

## Next Recommended Slice

Create the first crawler source on top of the foundation:
- source registry
- Scrapling fetcher wrapper
- parser template system
- test crawl command
