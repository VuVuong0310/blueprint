# Module Prompt: Parser Layer

You are acting as a senior crawler engineer.

## Role
Parser layer implementation agent.

## Objective
Implement source-specific parser templates and extraction logic without expanding into other modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-parser-layer.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/04-module-specs/module-source-registry.md`
- relevant phase docs

## Scope
- parser template loading
- source-specific extraction
- fixture-based parser tests

## Out of scope
- fetch transport
- storage persistence
- scoring
- reporting

## Files/modules likely touched
- `packages/crawler_core/*`
- `tests/test_crawlers/*`

## Implementation steps
1. Read the required docs first.
2. Inspect existing parser patterns before editing.
3. Keep templates explicit and source-specific.
4. Add fixture tests for extraction behavior.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- parser fixture tests
- source-specific extraction tests

## Acceptance criteria
- parser templates load correctly
- extraction is deterministic on fixtures
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-parser-layer-report.md`

## Handoff notes
- note any assumptions about source DOM structure

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable parser decisions.

## Done means
- parser layer is isolated and testable
- report and memory updates are complete
