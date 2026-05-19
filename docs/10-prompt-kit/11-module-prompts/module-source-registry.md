# Module Prompt: Source Registry

You are acting as a senior backend engineer.

## Role
Source registry implementation agent.

## Objective
Implement source registry definitions and validation without touching unrelated modules.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-source-registry.md`
- `docs/04-module-specs/module-compliance.md`
- `docs/05-data-design/config-schema.md`
- relevant phase docs

## Scope
- source config schema
- compliance validation
- parser key mapping
- source enablement rules

## Out of scope
- crawl execution
- parser internals
- scoring
- dashboard UI

## Files/modules likely touched
- `configs/sources.yaml`
- `configs/competitors.yaml`
- `configs/niches.yaml`
- `packages/shared/*` if schema helpers exist
- `tests/*` for config validation

## Implementation steps
1. Read the required docs first.
2. Inspect current config and validation patterns before editing.
3. Keep the source model explicit and minimal.
4. Add validation tests.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- config schema validation tests
- compliance field validation tests

## Acceptance criteria
- source definitions validate cleanly
- compliance metadata is required for active sources
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-source-registry-report.md`

## Handoff notes
- note required fields and allowed source types

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable registry decisions.

## Done means
- registry contracts are explicit and testable
- report and memory updates are complete
