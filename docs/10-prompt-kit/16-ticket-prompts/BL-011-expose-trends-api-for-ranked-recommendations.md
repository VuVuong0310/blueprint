# BL-011 Expose trends API for ranked recommendations

## Role
Backend Architect

## Objective
Publish the top scored trends through a read API that includes evidence and score breakdowns.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-05-trend-score.md`
- `docs/03-phase-plan/phase-04-trend-scoring.md`
- `docs/06-api-contracts/trends-api.md`
- `docs/04-module-specs/module-api.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket exposes the scoring output as a read API for later reporting and dashboard preview.

## Scope
- GET /trends
- trend detail or list response shape
- evidence and score breakdown inclusion
- simple filtering/sorting if needed

## Out of scope
- reporting generation
- dashboard UI
- writes or admin mutations

## Files likely touched
- `apps/api/*`
- `tests/*` for API coverage

## Step-by-step implementation plan
1. Inspect the scoring output contract from BL-010.
2. Add the trends read endpoint.
3. Keep the response evidence-first and stable.
4. Add contract tests and filter/sort checks if needed.
5. Write the implementation report.
6. Update `PROJECT_MEMORY.md` with durable API decisions.

## Test requirements
- endpoint contract test
- response shape validation

## Acceptance criteria
- GET /trends returns ranked trends
- evidence is included in the response
- filters and sorting are stable enough for dashboard preview
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-011-expose-trends-api-for-ranked-recommendations.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable API contract decisions.

## Handoff notes
- note stable response fields and sort behavior
- note what BL-012 will consume

## Stop conditions
Stop if the scoring output is not stable or if exposing the endpoint would require broader API refactors.
