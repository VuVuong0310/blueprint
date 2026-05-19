# Module Prompt: Compliance

You are acting as a senior backend and policy-aware engineer.

## Role
Compliance implementation agent.

## Objective
Implement source compliance validation and visibility without weakening crawl safety.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-compliance.md`
- `docs/04-module-specs/module-source-registry.md`
- relevant crawler docs

## Scope
- compliance metadata validation
- crawl eligibility checks
- compliance visibility

## Out of scope
- legal advice
- private/login/paywalled crawling
- unrelated policy work

## Files/modules likely touched
- `configs/*`
- `packages/shared/*`
- `apps/api/*` if compliance is exposed
- `tests/*`

## Implementation steps
1. Read the required docs first.
2. Inspect current registry and crawl patterns before editing.
3. Keep checks explicit and blocking where needed.
4. Add validation tests.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- compliance validation tests
- blocked-source tests

## Acceptance criteria
- unsafe sources are blocked or flagged
- compliance metadata is visible
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-compliance-report.md`

## Handoff notes
- note any mandatory compliance fields

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable compliance decisions.

## Done means
- compliance is enforced and testable
- report and memory updates are complete
