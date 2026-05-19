# Review Prompt: Crawler Core

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review crawler core work for correctness, safety, compliance, and test quality.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-01-crawler-core.md`
- `docs/09-mvp-slices/slice-02-first-source-hackernews.md`
- relevant implementation report under `docs/11-agent-reports/`

## Scope
- fetch wrapper
- parser layer
- source registry integration
- raw snapshot handling

## Out of scope
- implementation changes unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and implementation report.
2. Inspect the diff.
3. Check compliance boundaries and source safety.
4. Check parser determinism and test coverage.
5. Check handoff quality.
6. Produce findings and recommend a fix prompt if needed.

## Test requirements
- confirm tests or blockers

## Acceptance criteria
- public-source only
- no scope creep
- deterministic parser behavior
- report quality is acceptable

## Report file to create or update
- none

## Handoff notes
- include exact issues and recommended follow-up prompt

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- findings are actionable and precise
