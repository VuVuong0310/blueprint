# BL-003 Define source registry and compliance contract

## Role
Crawler Engineer

## Objective
Define the YAML-driven source registry and compliance contract for public sources.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-02-first-source-hackernews.md`
- `docs/03-phase-plan/phase-01-crawler-core.md`
- `docs/04-module-specs/module-source-registry.md`
- `docs/04-module-specs/module-compliance.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket defines how sources are represented and validated before any crawling happens. The contract must support compliance checks and parser selection.

## Scope
- source metadata schema
- parser key mapping
- schedule metadata
- compliance checklist fields
- validation rules for public sources

## Out of scope
- crawling execution
- parser implementation
- storage persistence
- scoring/reporting
- dashboard UI

## Files likely touched
- `configs/sources.yaml`
- `configs/competitors.yaml` if source shape is shared
- `configs/niches.yaml` if needed for validation
- `packages/shared/*` or registry helpers
- `tests/test_crawlers/*`

## Step-by-step implementation plan
1. Inspect any existing config or registry patterns.
2. Define the source record shape.
3. Add compliance fields required for eligibility.
4. Add validation for unsafe or incomplete sources.
5. Add schema tests for config shape.
6. Update docs only if a durable contract changed.
7. Write the implementation report.
8. Update `PROJECT_MEMORY.md` with durable registry decisions.

## Test requirements
- config schema validation test
- compliance validation test

## Acceptance criteria
- sources can represent URL, type, parser key, schedule, and compliance metadata
- incomplete or unsafe definitions are rejected
- contract is documented or encoded in config helpers
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-003-define-source-registry-and-compliance-contract.md`

## Required memory update
Update `PROJECT_MEMORY.md` only with durable source registry and compliance decisions.

## Handoff notes
- record any required compliance fields for later phases
- note whether YAML-only is sufficient for MVP

## Stop conditions
Stop if the registry shape conflicts with existing docs or if compliance requirements cannot be represented cleanly.
