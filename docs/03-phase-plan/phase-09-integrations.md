# Phase 09 Integrations

## Objective
Expand delivery beyond Markdown to Slack, and prepare the integration layer for later Notion and email support.

## Why this phase matters
Reports must reach the content team without manual copying.

## Scope
- Slack webhook integration
- integration config
- delivery status persistence
- future adapter hooks for Notion/email

## Out of scope
- full workflow automation
- broad third-party integration platform

## Sub-phases
1. webhook adapter
2. config handling
3. delivery status tracking
4. future connector scaffolding

## Deliverables
- Slack report sender
- integration records
- delivery diagnostics

## Required modules
- module-integrations
- module-reporting

## Dependencies
- Phase 05 Reporting

## Step-by-step execution plan
1. Define integration config model.
2. Implement Slack webhook sender.
3. Persist delivery status.
4. Leave clear extension points for Notion and email.

## Engineering tasks
### F9-T01
- Task ID: F9-T01
- Title: Define integration config model
- Owner role: Backend Architect
- Description: Specify how external delivery targets are configured.
- Inputs: Slack and future delivery needs
- Outputs: integration config contract
- Files likely touched: docs/05-data-design/*, configs/reports.yaml
- Acceptance criteria: integration config is explicit and validated
- Test requirements: config validation test
- Dependencies: Phase 05
- Estimated complexity: S

### F9-T02
- Task ID: F9-T02
- Title: Implement Slack webhook sender
- Owner role: Reporting Engineer
- Description: Send report content or summary payloads to Slack.
- Inputs: report payload
- Outputs: delivery result
- Files likely touched: packages/reporting/*
- Acceptance criteria: Slack receives a readable report summary
- Test requirements: mocked webhook test
- Dependencies: F9-T01
- Estimated complexity: M

### F9-T03
- Task ID: F9-T03
- Title: Persist delivery results
- Owner role: Backend Architect
- Description: Store success/failure and timestamps for delivered reports.
- Inputs: webhook result
- Outputs: delivery status record
- Files likely touched: apps/api/*, packages/shared/*
- Acceptance criteria: delivery history is queryable
- Test requirements: persistence test
- Dependencies: F9-T02
- Estimated complexity: S

## Risks
- Delivery status being disconnected from report generation.
- Integration config leaking secrets into repo or logs.
- Adding too many connectors too early.

## Definition of Done
- Slack delivery is working and tracked.
- Integration config is explicit.
- Future delivery adapters have clear extension points.

## Handoff notes for implementation agents
Treat integrations as adapters, not business logic. Keep the first delivery surface narrow and dependable.
