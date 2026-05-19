# BL-016 Create content queue MVP

## Role
Backend Architect

## Objective
Convert top recommendations into queue records with traceable evidence and simple statuses.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-10-content-queue-mvp.md`
- `docs/03-phase-plan/phase-08-content-queue.md`
- `docs/04-module-specs/module-content-queue.md`
- `docs/05-data-design/database-schema.md`
- `docs/06-api-contracts/content-queue-api.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket turns the recommendation output into a visible production backlog for the content team.

## Scope
- queue schema or model
- queue generation from trends or report output
- traceability to evidence and report
- simple status lifecycle

## Out of scope
- full task management
- approvals or assignments
- unrelated workflow tooling
- dashboard polish beyond what the contract requires

## Files likely touched
- `packages/content_queue/*`
- `apps/api/*`
- `infra/migrations/*` if queue tables are added
- `tests/*`

## Step-by-step implementation plan
1. Inspect the scoring and reporting outputs.
2. Define the minimal queue record shape.
3. Generate queue items from top recommendations.
4. Preserve evidence and report linkage.
5. Add queue generation and status tests.
6. Write the implementation report.
7. Update `PROJECT_MEMORY.md` with durable queue decisions.

## Test requirements
- queue generation test
- queue persistence test
- status lifecycle test if applicable

## Acceptance criteria
- top recommendations become queue items
- queue items retain evidence and report linkage
- basic status can be viewed or updated
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-016-create-content-queue-mvp.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable queue decisions.

## Handoff notes
- note queue lifecycle assumptions
- note what dashboard or API consumers should rely on

## Stop conditions
Stop if scoring/report outputs are unstable or if the ticket would become a full workflow-management feature.
