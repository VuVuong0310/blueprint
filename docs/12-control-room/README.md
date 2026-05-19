# Control Room

This folder contains lightweight operational tracking for multi-agent execution.

## Purpose
- Track implementation prompts, active agent windows, blockers, tests, phase status, slice status, and release readiness.
- Give future agents a single place to update execution state after completing a ticket or review.

## Files
- `execution-board.md` — live task tracker
- `agent-report-index.md` — index of reports from `docs/11-agent-reports/`
- `open-blockers.md` — active blockers and escalation path
- `decisions-needed.md` — pending architecture/product decisions
- `test-status.md` — latest validation commands and results
- `phase-status.md` — phase-by-phase progress summary
- `slice-status.md` — slice-by-slice progress summary
- `release-readiness.md` — MVP Definition of Done mapping

## Update rules
- Future agents should update this folder after any meaningful ticket, slice, or phase completion.
- Keep entries concise, factual, and time-stamped where possible.
- Use report paths and prompt paths instead of re-explaining the full work.
- Do not store secrets or transient debugging noise.

## Suggested workflow
1. Run the implementation prompt.
2. Write the implementation report in `docs/11-agent-reports/`.
3. Update `execution-board.md`.
4. Update `agent-report-index.md`.
5. Update blockers, decisions, test status, phase status, slice status, and release readiness as needed.
6. If there is a durable decision, update `PROJECT_MEMORY.md` too.
