# Phase 06 Admin Dashboard

## Objective
Provide a simple operator-facing dashboard for sources, crawl runs, trends, and report preview.

## Why this phase matters
Operators need visibility into the system, but only after the data pipeline produces useful outputs.

## Scope
- sources screen
- source detail
- crawl runs
- trends view
- report preview
- content queue preview

## Out of scope
- Advanced analytics
- Multi-role enterprise access control
- Complex charting

## Sub-phases
1. App shell and navigation
2. Sources and detail views
3. Runs and trends views
4. Report preview and queue views

## Deliverables
- Admin UI MVP
- Data table-based operator workflow

## Required modules
- module-admin-dashboard
- module-api
- module-auth-roles only if required

## Dependencies
- Phase 05 Reporting
- Phase 04 Trend Scoring
- Phase 02 Data Storage

## Step-by-step execution plan
1. Build app shell and layout.
2. Add sources list/detail views.
3. Add crawl run and trend views.
4. Add report preview page.
5. Add content queue preview page.
6. Validate with real API responses.

## Engineering tasks
### F6-T01
- Task ID: F6-T01
- Title: Scaffold dashboard app shell
- Owner role: Frontend Engineer
- Description: Create the dashboard shell, navigation, and shared layout.
- Inputs: API contract and UI requirements
- Outputs: dashboard scaffold
- Files likely touched: apps/admin-dashboard/*
- Acceptance criteria: pages render with shared shell and navigation
- Test requirements: basic render test
- Dependencies: Phase 06 start
- Estimated complexity: M

### F6-T02
- Task ID: F6-T02
- Title: Add sources list and detail views
- Owner role: Frontend Engineer
- Description: Display source metadata, compliance, and health information.
- Inputs: sources API
- Outputs: source screens
- Files likely touched: apps/admin-dashboard/*
- Acceptance criteria: list and detail views work from API data
- Test requirements: component tests
- Dependencies: API sources contract
- Estimated complexity: M

### F6-T03
- Task ID: F6-T03
- Title: Add runs, trends, and report preview views
- Owner role: Frontend Engineer
- Description: Provide simple operator views for runs, trends, and report previews.
- Inputs: runs/trends/reports APIs
- Outputs: dashboard views
- Files likely touched: apps/admin-dashboard/*
- Acceptance criteria: operator can inspect latest runs, trends, and report body
- Test requirements: page and API integration tests
- Dependencies: Phase 05, Phase 04
- Estimated complexity: L

## Risks
- UI complexity growing ahead of backend usefulness.
- Too many screens without strong data density.
- Poor navigation slowing operator workflows.

## Definition of Done
- Operators can review sources, runs, trends, and reports in the dashboard.
- UI is simple, stable, and connected to real data.

## Handoff notes for implementation agents
Keep the dashboard sparse and functional. Do not optimize for visual polish before workflow clarity.
