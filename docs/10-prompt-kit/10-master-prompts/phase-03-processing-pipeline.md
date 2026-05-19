# Master Prompt Phase 03 Processing Pipeline

You are acting as a senior data pipeline engineer.

## Role
Processing pipeline implementation agent.

## Objective
Implement deterministic normalization and deduplication for stored content items.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-03-processing-pipeline.md`
- `docs/04-module-specs/module-processing.md`
- `docs/05-data-design/database-schema.md`
- `docs/05-data-design/data-flow.md`
- relevant fixture or test docs only

## Scope
- URL normalization
- text normalization
- date normalization
- language normalization
- content hash generation
- dedupe logic
- keyword extraction

## Out of scope
- scoring
- report rendering
- integrations
- dashboard UI
- LLM-based normalization

## Files/modules likely touched
- `packages/processing/*`
- `tests/test_processing/*`
- `packages/shared/*` only if canonical helpers are needed

## Implementation steps
1. Read the required docs first.
2. Inspect current processing patterns before editing.
3. Implement deterministic normalization rules.
4. Add dedupe and keyword extraction.
5. Add fixture-based tests.
6. Run tests or explain why they cannot run.
7. Create a report under `docs/11-agent-reports/`.
8. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- normalization tests
- dedupe tests
- keyword extraction tests

## Acceptance criteria
- normalized output is deterministic
- duplicates collapse predictably
- keyword features are produced
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/phase-03-processing-pipeline-report.md`

## Handoff notes
- record any canonicalization assumptions
- record any edge cases that scoring must account for

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable processing decisions and progress.

## Done means
- processing is fixture-tested and deterministic
- report and memory updates are complete
