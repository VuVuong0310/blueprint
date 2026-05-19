# BL-014 Build dashboard shell and sources views

## Role
Frontend Engineer

## Objective
Create the admin dashboard shell and source list/detail views so operators can inspect source health and compliance.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-08-admin-source-ui.md`
- `docs/03-phase-plan/phase-06-admin-dashboard.md`
- `docs/04-module-specs/module-admin-dashboard.md`
- `docs/06-api-contracts/sources-api.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket gives operators a simple way to inspect sources, health, and compliance in the UI.

## Scope
- dashboard shell/navigation
- source list
- source detail
- compliance display
- source health summary

## Out of scope
- analytics dashboards
- advanced auth if not required
- report preview
- queue workflow

## Files likely touched
- `apps/admin-dashboard/*`
- `tests/*` if frontend tests exist

## Step-by-step implementation plan
1. Inspect dashboard structure and API client patterns.
2. Build the shell and navigation.
3. Add sources list and detail views.
4. Show compliance and health data clearly.
5. Add page or component tests if supported.
6. Write the implementation report.
7. Update `PROJECT_MEMORY.md` with durable dashboard decisions.

## Test requirements
- page render tests
- API data-loading tests

## Acceptance criteria
- dashboard shell renders consistently
- sources list and detail views display API data
- compliance status is visible
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-014-build-dashboard-shell-and-sources-views.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable dashboard decisions.

## Handoff notes
- note UI assumptions backend must preserve
- note any required source fields or response shapes

## Stop conditions
Stop if the API data contract is unstable or if the UI would require broader dashboard work.
