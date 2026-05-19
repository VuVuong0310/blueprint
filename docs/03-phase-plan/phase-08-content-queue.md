# Phase 08 Content Queue

## Objective
Turn recommendations into actionable queue records that a content team can review and execute.

## Why this phase matters
Recommendations are only valuable if they enter a visible production workflow.

## Scope
- content queue records
- queue status lifecycle
- queue-to-report traceability
- dashboard preview

## Out of scope
- Full project management suite
- Task assignments across teams
- Complex approvals

## Sub-phases
1. Queue data model
2. Queue creation rules
3. Queue status workflow
4. Queue views in dashboard

## Deliverables
- Content queue records
- Basic queue status transitions
- Queue visibility in UI/API

## Required modules
- module-content-queue
- module-api
- module-admin-dashboard
- module-reporting

## Dependencies
- Phase 04 Trend Scoring
- Phase 05 Reporting

## Step-by-step execution plan
1. Define queue record schema.
2. Create queue entries from scored trends.
3. Track queue lifecycle statuses.
4. Expose queue data to the dashboard.
5. Validate traceability to source evidence.

## Engineering tasks
### F8-T01
- Task ID: F8-T01
- Title: Define content queue schema
- Owner role: Backend Architect
- Description: Specify queue records, statuses, and traceability fields.
- Inputs: scored trends and report outputs
- Outputs: queue contract
- Files likely touched: docs/05-data-design/*, infra/migrations/*
- Acceptance criteria: queue supports source evidence and status transitions
- Test requirements: schema review
- Dependencies: Phase 04
- Estimated complexity: M

### F8-T02
- Task ID: F8-T02
- Title: Create queue generation workflow
- Owner role: Reporting Engineer
- Description: Generate queue records from top-ranked content recommendations.
- Inputs: scored trends
- Outputs: queue items
- Files likely touched: packages/reporting/*, packages/shared/*
- Acceptance criteria: top recommendations appear in a queue
- Test requirements: workflow test
- Dependencies: F8-T01
- Estimated complexity: M

### F8-T03
- Task ID: F8-T03
- Title: Add queue view to dashboard
- Owner role: Frontend Engineer
- Description: Show queue items, status, and evidence linkage in the admin UI.
- Inputs: queue API
- Outputs: queue UI
- Files likely touched: apps/admin-dashboard/*
- Acceptance criteria: queue items are visible and inspectable
- Test requirements: component/page test
- Dependencies: F8-T01, F8-T02
- Estimated complexity: M

## Risks
- Queue becoming a manual notes list rather than an operational artifact.
- Weak traceability to evidence.
- Status workflow too complex for MVP.

## Definition of Done
- Recommendations are translated into queue items.
- Queue records track status and evidence.
- Queue is visible in the dashboard.

## Handoff notes for implementation agents
Keep the queue minimal and operational. Do not add task management complexity beyond what the content team needs.
