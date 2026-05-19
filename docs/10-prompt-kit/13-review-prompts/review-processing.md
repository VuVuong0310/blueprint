# Review Prompt: Processing

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review processing work for determinism, dedupe correctness, and test quality.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-03-processing-pipeline.md`
- `docs/09-mvp-slices/slice-04-basic-processing.md`
- relevant implementation report under `docs/11-agent-reports/`

## Scope
- normalization
- dedupe
- keyword extraction

## Out of scope
- implementation changes unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and report.
2. Inspect the diff.
3. Check determinism and explainability.
4. Check test coverage and edge cases.
5. Check handoff notes.
6. Produce findings and recommend a fix prompt if needed.

## Test requirements
- verify processing tests or blockers

## Acceptance criteria
- deterministic output
- duplicate handling is correct
- tests are adequate

## Report file to create or update
- none

## Handoff notes
- include exact issues and any follow-up prompt

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- findings are explicit and actionable
