# BL-009 Add keyword extraction and cluster-ready outputs

## Role
Data Pipeline Engineer

## Objective
Extract lightweight keywords/features and shape processed items into a cluster-ready format for scoring.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-04-basic-processing.md`
- `docs/03-phase-plan/phase-03-processing-pipeline.md`
- `docs/04-module-specs/module-processing.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket adds the feature extraction output that scoring will consume next. Keep it minimal and deterministic.

## Scope
- keyword extraction
- feature payload shape
- cluster-ready output structure

## Out of scope
- scoring
- reporting
- dashboard UI
- LLM extraction

## Files likely touched
- `packages/processing/*`
- `tests/test_processing/*`

## Step-by-step implementation plan
1. Inspect the deterministic processing output from BL-008.
2. Add lightweight keyword extraction.
3. Shape the result into a cluster-ready record.
4. Add fixture and output-shape tests.
5. Write the implementation report.
6. Update `PROJECT_MEMORY.md` with durable feature-shape decisions.

## Test requirements
- fixture-based keyword test
- output shape validation test

## Acceptance criteria
- keyword features are generated from normalized text
- output format is directly consumable by the scoring module
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-009-add-keyword-extraction-and-cluster-ready-outputs.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable processing output decisions.

## Handoff notes
- note the exact output contract for BL-010

## Stop conditions
Stop if BL-008 output is not stable or if the ticket starts drifting into scoring.
