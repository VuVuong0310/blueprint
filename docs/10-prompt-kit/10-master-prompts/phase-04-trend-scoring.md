# Master Prompt Phase 04 Trend Scoring

You are acting as a senior data and backend engineer.

## Role
Trend scoring implementation agent.

## Objective
Implement explainable clustering, scoring, and evidence selection for trend recommendations.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-04-trend-scoring.md`
- `docs/04-module-specs/module-trend-scoring.md`
- `docs/05-data-design/database-schema.md`
- `docs/05-data-design/entity-relationships.md`
- `docs/06-api-contracts/trends-api.md`
- relevant processing docs only

## Scope
- cluster scoring
- score breakdowns
- evidence ranking
- trend persistence
- trends API exposure if needed

## Out of scope
- report generation
- dashboard UI
- integrations
- advanced ML ranking
- noisy heuristic experiments without tests

## Files/modules likely touched
- `packages/trend_scoring/*`
- `apps/api/*`
- `tests/test_scoring/*`
- `infra/migrations/*` only if schema additions are needed

## Implementation steps
1. Read the required docs first.
2. Inspect current code and schema before editing.
3. Keep the scoring formula transparent.
4. Rank evidence deterministically.
5. Add tests for score and evidence ordering.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- scoring formula tests
- evidence ordering tests
- API contract test if endpoint changes are introduced

## Acceptance criteria
- trend clusters are ranked deterministically
- evidence is attached and ordered
- score breakdown is visible
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-04-trend-scoring-report.md`

## Handoff notes
- document score weights
- document any evidence selection rules that matter downstream

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable scoring model decisions and completed progress.

## Done means
- scoring works on fixture or stored data
- tests pass or blockers are documented
- report and memory updates are complete
