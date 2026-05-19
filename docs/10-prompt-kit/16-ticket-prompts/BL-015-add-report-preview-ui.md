# BL-015 Add report preview UI

## Role
Frontend Engineer

## Objective
Let operators preview the latest Markdown report and inspect evidence-linked recommendations inside the dashboard.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-09-report-preview-ui.md`
- `docs/03-phase-plan/phase-06-admin-dashboard.md`
- `docs/04-module-specs/module-admin-dashboard.md`
- `docs/06-api-contracts/reports-api.md`
- `docs/06-api-contracts/trends-api.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket displays the latest evidence-backed recommendation report in the dashboard.

## Scope
- latest report view
- report body preview
- evidence references

## Out of scope
- scoring changes
- Slack delivery
- complex analytics UI

## Files likely touched
- `apps/admin-dashboard/*`
- `tests/*` if frontend tests exist

## Step-by-step implementation plan
1. Inspect the report API contract.
2. Add the report preview route/page.
3. Render the latest report body and evidence links.
4. Add tests if the project uses them.
5. Write the implementation report.
6. Update `PROJECT_MEMORY.md` with durable dashboard decisions.

## Test requirements
- page render test
- report data-loading test

## Acceptance criteria
- latest report renders
- top recommendations are visible
- evidence is accessible
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-015-add-report-preview-ui.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable dashboard decisions.

## Handoff notes
- note preview data shape requirements
- note any fields the backend must preserve

## Stop conditions
Stop if the report API is not stable or if the work would drift into dashboard analytics.
