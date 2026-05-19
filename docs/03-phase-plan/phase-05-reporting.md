# Phase 05 Reporting

## Objective
Generate a daily Markdown report and support report preview and lightweight delivery.

## Why this phase matters
The product must output a concrete daily answer before the dashboard becomes valuable.

## Scope
- Markdown report generation
- report preview API
- Slack webhook sender
- report artifact persistence

## Out of scope
- enterprise delivery workflows
- complex template editor
- rich analytics UI

## Sub-phases
1. report structure design
2. Markdown rendering
3. preview API
4. Slack delivery adapter

## Deliverables
- daily Markdown report
- report preview endpoint
- Slack delivery hook

## Required modules
- module-reporting
- module-integrations
- module-llm-insight-generator only if evidence-grounded prose is introduced

## Dependencies
- Phase 04 Trend Scoring
- Phase 02 Data Storage

## Step-by-step execution plan
1. Define report sections and evidence format.
2. Render top 3 recommendations into Markdown.
3. Persist the report artifact.
4. Expose the latest report via API.
5. Send the report to Slack.

## Engineering tasks
### F5-T01
- Task ID: F5-T01
- Title: Define report structure and section ordering
- Owner role: Reporting Engineer
- Description: Specify the canonical Markdown structure for the daily report.
- Inputs: trends and evidence format
- Outputs: report contract
- Files likely touched: packages/reporting/*, docs/06-api-contracts/*
- Acceptance criteria: report sections are fixed and understandable
- Test requirements: structure review
- Dependencies: Phase 04
- Estimated complexity: M

### F5-T02
- Task ID: F5-T02
- Title: Implement Markdown report renderer
- Owner role: Reporting Engineer
- Description: Convert scored recommendations into a Markdown daily report.
- Inputs: scored trends
- Outputs: markdown body and report artifact
- Files likely touched: packages/reporting/*
- Acceptance criteria: report answers what to create today and why
- Test requirements: snapshot rendering test
- Dependencies: F5-T01
- Estimated complexity: M

### F5-T03
- Task ID: F5-T03
- Title: Add report preview API
- Owner role: Backend Architect
- Description: Expose the latest report body for dashboard preview.
- Inputs: report artifact
- Outputs: report preview endpoint
- Files likely touched: apps/api/*
- Acceptance criteria: API returns the latest report markdown and metadata
- Test requirements: contract test
- Dependencies: F5-T02
- Estimated complexity: S

### F5-T04
- Task ID: F5-T04
- Title: Add Slack delivery adapter
- Owner role: Reporting Engineer
- Description: Send the report summary to Slack and persist delivery status.
- Inputs: markdown report or summary payload
- Outputs: delivery status record
- Files likely touched: packages/reporting/*, packages/shared/*
- Acceptance criteria: Slack delivery success or failure is stored
- Test requirements: mocked webhook test
- Dependencies: F5-T02
- Estimated complexity: M

## Risks
- Report becoming vague if evidence formatting is weak.
- Slack delivery blocking the reporting pipeline.
- Overcomplicated templating for the first report.

## Definition of Done
- A daily Markdown report is generated.
- The report can be previewed via API.
- Slack delivery works with stored delivery status.

## Handoff notes for implementation agents
Keep the report short, evidence-backed, and reproducible. Do not add elaborate templating before the first daily report is working.
