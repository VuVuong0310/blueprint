# Content Trend OS

Content Trend OS is an MVP system for discovering public trend signals, normalizing and clustering them, scoring the strongest opportunities, and generating daily content recommendations for a content team.

## MVP question
What are the top 3 content pieces we should create today, and what evidence supports them?

## Current setup
- Project instructions: `CLAUDE.md`
- Durable project memory: `PROJECT_MEMORY.md`
- Claude roles, commands, and skills: `.claude/`
- Environment template: `.env.example`
- Local infra bootstrap: `docker-compose.yml`

## Stack
- Backend API: FastAPI
- Worker/crawler: Python + Scrapling
- Database: PostgreSQL
- Queue/cache: Redis with RQ or Celery
- Scheduler: APScheduler first, Celery Beat later
- Dashboard: Next.js + Tailwind + shadcn/ui
- Storage: local filesystem first, S3/R2-compatible later
- Reports: Markdown first, then Slack webhook, Notion, and email
- Deployment: Docker Compose on a VPS

## Build plan
1. Repo skeleton and shared infrastructure.
2. Crawling and raw content persistence.
3. Normalization, dedupe, clustering.
4. Scoring and evidence selection.
5. Report generation and distribution.
6. Admin dashboard.

## Notes
This repository is being set up with a review-first workflow and a persistent memory layer to keep implementation decisions stable and token-efficient.
