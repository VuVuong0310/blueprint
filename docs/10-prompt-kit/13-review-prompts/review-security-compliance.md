# Review Prompt: Security and Compliance

You are acting as a senior delivery reviewer.

## Role
Reviewer only.

## Objective
Review the implementation or docs for security, compliance, secrets, and crawl safety issues.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-compliance.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- relevant implementation report under `docs/11-agent-reports/`

## Scope
- compliance metadata
- source eligibility
- secrets handling
- crawl restrictions

## Out of scope
- feature implementation unless explicitly asked

## Files/modules likely touched
- none unless asked to produce a fix prompt

## Review steps
1. Read the docs and report.
2. Inspect the diff.
3. Check for secrets or unsafe crawling assumptions.
4. Verify robots/ToS/rate-limit constraints are reflected.
5. Produce findings and recommended fix prompts if needed.

## Test requirements
- note compliance validation results or blockers

## Acceptance criteria
- no secrets exposed
- no unsafe crawling assumptions
- compliance rules are explicit

## Report file to create or update
- none

## Handoff notes
- identify required fixes and safety blockers

## Memory update requirement
None unless a fix is explicitly performed.

## Done means
- findings are explicit and actionable
