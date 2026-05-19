# Slice Prompt: Basic Processing

You are acting as a senior data pipeline engineer.

## Role
Processing implementation agent.

## Objective
Implement Slice 04 only: normalization, dedupe, and keyword extraction.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/09-mvp-slices/slice-04-basic-processing.md`
- `docs/03-phase-plan/phase-03-processing-pipeline.md`
- `docs/04-module-specs/module-processing.md`
- `docs/05-data-design/data-flow.md`

## Scope
- URL normalization
- text normalization
- date normalization
- language normalization
- content hash
- dedupe
- keyword extraction

## Out of scope
- scoring
- reporting
- dashboard UI
- LLM extraction

## Files/modules likely touched
- `packages/processing/*`
- `tests/test_processing/*`

## Implementation steps
1. Read the required docs first.
2. Inspect the repo before editing.
3. Keep logic deterministic.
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
- duplicates collapse predictably
- keyword features are produced
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/slice-04-basic-processing-report.md`

## Handoff notes
- note canonicalization assumptions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable processing decisions.

## Done means
- Slice 04 is testable and isolated
- report and memory updates are complete
