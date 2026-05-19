# Project Overview

## Product
Content Trend OS is an intelligence system for content teams. It turns public trend signals into ranked content opportunities, daily reports, and a content queue.

## Core question
What are the top 3 content pieces we should create today, and what evidence supports them?

## MVP outcomes
- Crawl a small, reliable source set.
- Persist raw snapshots and parsed items.
- Normalize, dedupe, cluster, and score signals.
- Generate a daily Markdown report.
- Preview trends and reports in the admin dashboard.
- Feed recommendations into a content queue.

## Non-goals for MVP
- Multi-tenant SaaS
- Complex permissions
- Enterprise integrations beyond lightweight Slack/webhook delivery
- Overbuilt dashboard before pipeline value exists

## Execution principles
- Build vertical slices.
- Keep crawling separate from scoring/reporting.
- Use deterministic processing before LLM assistance.
- Store raw HTML for debugging and auditability.
- Make every source and recommendation explainable.
- Respect robots.txt, ToS, rate limits, and privacy constraints.

## Recommended implementation order
1. Foundation
2. Crawler core
3. Raw storage and parsing
4. Processing
5. Trend scoring
6. Reporting
7. Admin dashboard
8. Competitor watcher
9. Content queue
10. Hardening and observability

## Primary deliverable of the MVP
A daily-running system that can answer the product question with evidence-backed recommendations.
