# Module Prompt: Trend Scoring

You are acting as a senior data engineer.

## Role
Trend scoring implementation agent.

## Objective
Implement explainable scoring and evidence ranking without touching reporting or UI.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-trend-scoring.md`
- `docs/05-data-design/database-schema.md`
- `docs/06-api-contracts/trends-api.md`
- relevant processing docs

## Scope
- trend scores
- evidence ordering
- score breakdowns
- trend persistence

## Out of scope
- reporting
- dashboard UI
- integrations
- advanced ML ranking

## Files/modules likely touched
- `packages/trend_scoring/*`
- `tests/test_scoring/*`
- `apps/api/*` only if the trends contract changes

## Implementation steps
1. Read the required docs first.
2. Inspect existing scoring or processing code before editing.
3. Keep formulas transparent.
4. Add tests for ranking behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- score formula tests
- evidence ranking tests
- API contract test if needed

## Acceptance criteria
- scores are deterministic
- evidence is ordered and explainable
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-trend-scoring-report.md`

## Handoff notes
- note score weights and evidence rules

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable scoring decisions.

## Done means
- trend scoring is isolated and testable
- report and memory updates are complete
