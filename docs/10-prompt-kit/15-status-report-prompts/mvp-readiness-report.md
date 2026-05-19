# Status Report Prompt: MVP Readiness

You are acting as a senior delivery coordinator.

## Role
Status reporting agent.

## Objective
Assess MVP readiness using docs, reports, memory, and repo state.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/00-project-overview.md`
- `docs/01-product-requirements.md`
- `docs/02-execution-roadmap.md`
- all relevant phase/module/slice docs
- `docs/11-agent-reports/*`
- current repo status

## Scope
- readiness assessment
- missing slices
- top blockers
- next safe release path

## Out of scope
- implementation code

## Output requirements
- readiness summary
- completed vs missing work
- critical blockers
- recommended release path

## Report file to create or update
- `docs/11-agent-reports/mvp-readiness-report.md`

## Memory update requirement
Only if durable readiness assumptions changed.

## Done means
- the operator knows whether MVP release is realistic and what blocks it
