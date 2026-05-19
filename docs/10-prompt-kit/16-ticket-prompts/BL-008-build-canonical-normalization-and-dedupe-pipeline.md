# BL-008 Build canonical normalization and dedupe pipeline

## Role
Data Pipeline Engineer

## Objective
Normalize URL, text, date, and language fields; generate content hashes; and deduplicate stored items deterministically.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-04-basic-processing.md`
- `docs/03-phase-plan/phase-03-processing-pipeline.md`
- `docs/04-module-specs/module-processing.md`
- `docs/05-data-design/data-flow.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket turns raw content items into canonical processed records that scoring can trust.

## Scope
- URL normalization
- text normalization
- date normalization
- language normalization
- content hashes
- dedupe logic

## Out of scope
- scoring
- reporting
- dashboard UI
- LLM extraction

## Files likely touched
- `packages/processing/*`
- `tests/test_processing/*`

## Step-by-step implementation plan
1. Inspect the storage output contract.
2. Define deterministic normalization rules.
3. Implement dedupe logic using content hashes or canonical keys.
4. Add fixture-based normalization and dedupe tests.
5. Write the implementation report.
6. Update `PROJECT_MEMORY.md` with durable processing decisions.

## Test requirements
- normalization unit tests
- dedupe regression tests

## Acceptance criteria
- normalization produces canonical fields
- duplicates collapse by deterministic rules
- processed items are reproducible from fixtures
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-008-build-canonical-normalization-and-dedupe-pipeline.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable processing decisions.

## Handoff notes
- note canonicalization assumptions and edge cases
- note what BL-009 should consume next

## Stop conditions
Stop if the input storage contract is not stable or if normalization rules become speculative.
