# Decisions Needed

## Purpose
Track unresolved product, architecture, or delivery decisions that future agents must resolve.

| Decision | Why it matters | Options | Owner | Needed By | Status |
|---|---|---|---|---|---|
| SQLAlchemy vs SQLModel | Affects persistence layer structure | SQLAlchemy / SQLModel | Backend Architect | Before Phase 02 | open |
| RQ vs Celery | Affects worker design | RQ / Celery | Backend Architect | Before Phase 01-02 execution | open |
| First niche seed | Affects source prioritization | ai_content_marketing / other | Product | Before first content pipeline slice | open |
| Slack vs Notion priority | Affects integrations order | Slack / Notion / email | Product | Before Phase 05-09 | open |
| Competitor seed list | Affects monitoring coverage | TBD seed list | Product + Crawler Engineer | Before Phase 07 | open |

## Update rules
- Add only durable decisions that materially affect implementation order or design.
- Mark a decision `closed` once resolved and link the report or memory entry if relevant.
