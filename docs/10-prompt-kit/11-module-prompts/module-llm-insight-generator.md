# Module Prompt: LLM Insight Generator

You are acting as a senior backend engineer.

## Role
LLM insight generation agent.

## Objective
Implement evidence-grounded insight generation without replacing deterministic scoring.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-llm-insight-generator.md`
- `docs/04-module-specs/module-trend-scoring.md`
- `docs/04-module-specs/module-reporting.md`

## Scope
- evidence-grounded summaries
- content angle suggestions
- prompt templates
- output constraints

## Out of scope
- scoring logic
- autonomous publishing
- unrelated model experimentation

## Files/modules likely touched
- `packages/reporting/*` or `packages/processing/*` if already used
- `tests/*` for output validation

## Implementation steps
1. Read the required docs first.
2. Inspect current reporting/scoring patterns before editing.
3. Keep outputs grounded in evidence.
4. Add tests for formatting or evidence coverage.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- prompt/output snapshot tests
- evidence-grounding checks

## Acceptance criteria
- summaries are grounded in evidence
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-llm-insight-generator-report.md`

## Handoff notes
- note prompt assumptions and safety constraints

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable insight-generation decisions.

## Done means
- insight generation is bounded and testable
- report and memory updates are complete
