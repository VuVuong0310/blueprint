# Review Prompt: Reporting

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review report generation and delivery work for correctness, evidence grounding, and handoff quality.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-05-reporting.md`
- `docs/09-mvp-slices/slice-06-markdown-report.md`
- `docs/09-mvp-slices/slice-07-slack-report.md`
- relevant implementation report under `docs/11-agent-reports/`

## Scope
- Markdown report generation
- preview handling
- Slack delivery
- report persistence

## Out of scope
- implementation changes unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and report.
2. Inspect the diff.
3. Check evidence grounding and report clarity.
4. Check delivery reliability and tests.
5. Check handoff notes.
6. Produce findings and recommend a fix prompt if needed.

## Test requirements
- verify report tests or blockers

## Acceptance criteria
- report is useful and evidence-backed
- delivery is not brittle
- tests are adequate

## Report file to create or update
- none

## Handoff notes
- include exact issues and follow-up prompt

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- findings are explicit and actionable
