# Review Prompt: Foundation

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review the foundation implementation for correctness, safety, scope control, and handoff quality.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/03-phase-plan/phase-00-foundation.md`
- `docs/09-mvp-slices/slice-01-foundation-healthcheck.md`
- the implementation report under `docs/11-agent-reports/`

## Scope
- foundation slice only
- repo skeleton
- compose
- health endpoint
- shared settings/logger/db modules

## Out of scope
- implementation changes unless explicitly asked
- later phases

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and implementation report.
2. Inspect the diff or changed files.
3. Evaluate correctness and test coverage.
4. Check for compliance and secrets issues.
5. Check handoff and memory update quality.
6. Produce findings and, if needed, recommend a fix prompt.

## Test requirements
- verify tests run or note blockers

## Acceptance criteria
- foundation is runnable
- no scope creep
- no safety issues
- report quality is acceptable

## Report file to create or update
- none; this prompt produces a review finding summary in chat unless a report is explicitly requested

## Handoff notes
- list blocking issues clearly
- recommend next prompt only if safe to proceed

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- review findings are explicit and actionable
- no implementation code was changed
