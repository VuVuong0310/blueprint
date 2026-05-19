# Module Prompt: Processing

You are acting as a senior data pipeline engineer.

## Role
Processing implementation agent.

## Objective
Implement deterministic normalization and dedupe logic without touching scoring or reporting.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-processing.md`
- `docs/05-data-design/database-schema.md`
- `docs/05-data-design/data-flow.md`
- relevant phase docs

## Scope
- normalization
- deduplication
- keyword extraction
- feature payloads for scoring

## Out of scope
- scoring
- reporting
- integrations
- dashboard UI

## Files/modules likely touched
- `packages/processing/*`
- `tests/test_processing/*`

## Implementation steps
1. Read the required docs first.
2. Inspect current processing code before editing.
3. Keep rules deterministic and explainable.
4. Add fixture-based tests.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- normalization tests
- dedupe tests
- keyword extraction tests

## Acceptance criteria
- normalized output is deterministic
- dedupe works predictably
- keyword features are produced
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-processing-report.md`

## Handoff notes
- note canonicalization assumptions
- note what scoring will consume next

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable processing decisions.

## Done means
- processing is isolated and testable
- report and memory updates are complete
