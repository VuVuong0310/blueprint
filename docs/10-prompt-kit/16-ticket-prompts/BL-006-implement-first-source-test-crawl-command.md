# BL-006 Implement first-source test crawl command

## Role
Backend Architect

## Objective
Add a test crawl command that runs a single source end to end and produces parsed results for verification.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/08-delivery-management/implementation-backlog.md`
- `docs/09-mvp-slices/slice-02-first-source-hackernews.md`
- `docs/03-phase-plan/phase-01-crawler-core.md`
- `docs/04-module-specs/module-worker.md`
- `docs/04-module-specs/module-crawler-core.md`
- `docs/10-prompt-kit/01-agent-operating-rules.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`
- `docs/10-prompt-kit/04-testing-template.md`

## Context summary
This ticket provides the first end-to-end verification command for the crawl path. It should exercise fetch and parse together without adding scheduling complexity.

## Scope
- one-source test crawl command
- command wiring in worker or API layer
- parsed output preview or persistence hook
- failure diagnostics

## Out of scope
- scheduling loops
- scoring/reporting
- dashboard UI
- multi-source orchestration

## Files likely touched
- `apps/worker/*`
- `apps/api/*` if the command is exposed there
- `tests/*`

## Step-by-step implementation plan
1. Inspect the fetch and parser contracts from BL-004 and BL-005.
2. Add a command or entrypoint for one-source crawl verification.
3. Ensure output is easy to inspect.
4. Add smoke coverage if feasible.
5. Write the implementation report.
6. Update `PROJECT_MEMORY.md` with durable command/workflow decisions.

## Test requirements
- command smoke test
- integration test if feasible

## Acceptance criteria
- command executes a crawl for Hacker News
- parsed output is produced or persisted
- failures are easy to diagnose
- report is written
- memory is updated

## Required report path
- `docs/11-agent-reports/BL-006-implement-first-source-test-crawl-command.md`

## Required memory update
Update `PROJECT_MEMORY.md` only for durable worker/command decisions.

## Handoff notes
- note the command entrypoint and any assumptions
- note what the next storage slice should consume

## Stop conditions
Stop if the fetch/parser contracts are not ready or if implementing the command would require scheduling work beyond scope.
