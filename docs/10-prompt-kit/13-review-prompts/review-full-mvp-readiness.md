# Review Prompt: Full MVP Readiness

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review the project state for MVP readiness across docs, implementation, testing, and handoff quality.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/00-project-overview.md`
- `docs/01-product-requirements.md`
- `docs/02-execution-roadmap.md`
- all relevant phase, module, slice, and delivery docs
- implementation reports under `docs/11-agent-reports/`

## Scope
- end-to-end MVP readiness
- blocking gaps
- missing evidence
- unresolved dependencies

## Out of scope
- implementation changes unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and reports.
2. Inspect the current state summary.
3. Check phase completion and slice completion evidence.
4. Check compliance, observability, and source health coverage.
5. Produce readiness findings and recommend fix prompts if needed.

## Test requirements
- summarize test status across the project

## Acceptance criteria
- major MVP blockers are known
- remaining work is ordered
- review is evidence-based

## Report file to create or update
- none

## Handoff notes
- include a prioritized MVP gap list
- include next safe task order

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- readiness findings are explicit and actionable
