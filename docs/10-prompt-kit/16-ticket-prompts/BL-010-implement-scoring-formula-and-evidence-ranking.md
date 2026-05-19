# BL-010 Implement scoring formula and evidence ranking

## Role
Data Pipeline Engineer

## Objective
Score trend clusters with explainable weights and rank evidence items so the strongest recommendations are visible.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-05-trend-score.md`
- `docs/03-phase-plan/phase-04-trend-scoring.md`
- `docs/04-module-specs/module-trend-scoring.md`
- `docs/05-data-design/database-schema.md`
- `docs/06-api-contracts/trends-api.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket turns processed clusters into ranked recommendations with evidence and explainable scores.

## Scope
- score formula
- explainable weights
- evidence ranking
- trend persistence if needed

## Out of scope
- reporting
- dashboard UI
- advanced ML ranking
- auto-publishing

## Files likely touched
- `packages/trend_scoring/*`
- `tests/test_scoring/*`
- `infra/migrations/*` if trend persistence is added here

## Step-by-step implementation plan
1. Inspect the processed output contract from BL-008 and BL-009.
2. Define a simple transparent scoring formula.
3. Rank evidence items per cluster.
4. Persist or return score breakdowns.
5. Add formula and ranking tests.
6. Write the implementation report.
7. Update `PROJECT_MEMORY.md` with durable scoring decisions.

## Test requirements
- scoring formula tests
- evidence ranking tests

## Acceptance criteria
- trend clusters receive reproducible scores
- each trend includes ranked evidence
- score breakdown is stored or returned
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-010-implement-scoring-formula-and-evidence-ranking.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable scoring decisions.

## Handoff notes
- note score weights and evidence rules
- note what BL-011 should expose next

## Stop conditions
Stop if the upstream processed output is not stable or if the scoring model becomes too complex for the ticket.
