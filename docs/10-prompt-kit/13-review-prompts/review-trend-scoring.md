# Review Prompt: Trend Scoring

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review scoring work for transparency, evidence quality, and contract correctness.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-04-trend-scoring.md`
- `docs/09-mvp-slices/slice-05-trend-score.md`
- relevant implementation report under `docs/11-agent-reports/`

## Scope
- score formula
- evidence ranking
- trend persistence
- API contract effects

## Out of scope
- implementation changes unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and report.
2. Inspect the diff.
3. Check score transparency and evidence grounding.
4. Check tests and edge cases.
5. Check handoff quality.
6. Produce findings and recommend a fix prompt if needed.

## Test requirements
- verify scoring tests or blockers

## Acceptance criteria
- scoring is explainable
- evidence is ordered correctly
- tests are adequate

## Report file to create or update
- none

## Handoff notes
- include any scoring or evidence issues

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- findings are explicit and actionable
