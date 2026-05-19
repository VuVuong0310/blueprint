# BL-012 Generate Markdown daily report and report preview API

## Role
Reporting Engineer

## Objective
Render the top 3 recommendations into a daily Markdown report and expose the latest report through a preview API.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-06-markdown-report.md`
- `docs/03-phase-plan/phase-05-reporting.md`
- `docs/04-module-specs/module-reporting.md`
- `docs/06-api-contracts/reports-api.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket produces the first daily decision artifact. It should be concise, evidence-backed, and reproducible.

## Scope
- Markdown report rendering
- report artifact persistence
- latest report preview API
- top 3 recommendation formatting

## Out of scope
- Slack delivery
- dashboard polish
- advanced templating
- unrelated analytics

## Files likely touched
- `packages/reporting/*`
- `apps/api/*`
- `tests/test_reporting/*`

## Step-by-step implementation plan
1. Inspect the trend API and scoring output.
2. Define the report structure and section order.
3. Render the top 3 recommendations into Markdown.
4. Persist the report artifact.
5. Expose the latest report through an API endpoint.
6. Add snapshot and contract tests.
7. Write the implementation report.
8. Update `PROJECT_MEMORY.md` with durable reporting decisions.

## Test requirements
- snapshot rendering test
- preview API contract test

## Acceptance criteria
- report answers what to create today and why
- report includes supporting evidence
- latest report can be fetched from the API
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-012-generate-markdown-daily-report-and-report-preview-api.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable reporting decisions.

## Handoff notes
- note report sections and artifact path
- note what BL-013 can deliver next

## Stop conditions
Stop if the scoring output is not stable or if the report would need speculative narrative content.
