# Status Report Prompt: Update Control Room

You are acting as a senior delivery coordinator.

## Role
Control room update agent.

## Objective
Read the latest implementation and review reports, then update the control room docs to reflect actual progress.

## Required reading
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/11-agent-reports/*`
- `docs/12-control-room/README.md`
- `docs/12-control-room/execution-board.md`
- `docs/12-control-room/agent-report-index.md`
- `docs/12-control-room/open-blockers.md`
- `docs/12-control-room/decisions-needed.md`
- `docs/12-control-room/test-status.md`
- `docs/12-control-room/phase-status.md`
- `docs/12-control-room/slice-status.md`
- `docs/12-control-room/release-readiness.md`
- `docs/10-prompt-kit/02-report-template.md`
- `docs/10-prompt-kit/03-handoff-template.md`

## Objective details
- scan all latest agent reports
- identify completed tasks, active blockers, and unresolved decisions
- update execution board, report index, blockers, test status, phase status, slice status, and release readiness
- keep updates concise, factual, and time-stamped where possible

## Scope
- control room markdown only
- no product code

## Out of scope
- implementation changes
- rewriting historical reports
- changing backlog priorities unless the evidence requires it

## Output requirements
- control room docs updated to reflect latest reports
- any new blockers recorded
- any resolved blockers removed or closed
- readiness table updated against current state

## Stop conditions
Stop if latest reports are missing, contradictory, or lack enough information to update the control room cleanly. In that case, record the ambiguity in `open-blockers.md` or `decisions-needed.md` and explain the gap in the report.
