# Review Prompt: Admin Dashboard

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review dashboard work for usability, contract correctness, and scope control.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-06-admin-dashboard.md`
- `docs/09-mvp-slices/slice-08-admin-source-ui.md`
- `docs/09-mvp-slices/slice-09-report-preview-ui.md`
- relevant implementation report under `docs/11-agent-reports/`

## Scope
- source screens
- run screens
- trends screens
- report preview screens

## Out of scope
- implementation changes unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and report.
2. Inspect the diff.
3. Check UI usefulness and contract correctness.
4. Check tests and handoff notes.
5. Produce findings and recommend a fix prompt if needed.

## Test requirements
- verify frontend tests or blockers

## Acceptance criteria
- dashboard is usable
- scope is still narrow
- tests are adequate

## Report file to create or update
- none

## Handoff notes
- include exact issues and follow-up prompt

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- findings are explicit and actionable
