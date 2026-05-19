# BL-017 Add source compliance and operational observability guardrails

## Role
Backend Architect

## Objective
Standardize logging, add failure visibility, and ensure compliance metadata and source health are visible across the system.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/03-phase-plan/phase-10-hardening-observability.md`
- `docs/04-module-specs/module-observability.md`
- `docs/04-module-specs/module-compliance.md`
- `docs/04-module-specs/module-worker.md`
- `docs/06-api-contracts/health-api.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket improves daily operability by making source health, crawl failures, and compliance status visible and consistent.

## Scope
- structured logging conventions
- run/source correlation fields
- crawl and processing failure visibility
- compliance metadata surface area

## Out of scope
- large observability platform
- unrelated SRE tooling
- major schema redesigns

## Files likely touched
- `packages/shared/*`
- `apps/api/*`
- `apps/worker/*`
- `configs/*.yaml`
- `tests/*`

## Step-by-step implementation plan
1. Inspect current logging and status patterns.
2. Standardize structured fields.
3. Surface failure and health data where needed.
4. Ensure compliance metadata is available to operators.
5. Add tests or validation for the new observability contract.
6. Write the implementation report.
7. Update `PROJECT_MEMORY.md` with durable observability decisions.

## Test requirements
- logging format test
- observability hook test
- compliance validation test

## Acceptance criteria
- logs include source and run correlation fields
- crawl and processing failures are diagnosable
- compliance metadata is surfaced for operators
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-017-add-source-compliance-and-operational-observability-guardrails.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable observability and compliance decisions.

## Handoff notes
- note stable logging fields and any health endpoints affected
- note what later slices should rely on

## Stop conditions
Stop if the observability work would require a broader platform or if compliance state cannot be represented cleanly.
