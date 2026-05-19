# Status Report Prompt: Phase Completion

You are acting as a senior delivery coordinator.

## Role
Status reporting agent.

## Objective
Summarize completion of a phase and its handoff status.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- the completed phase doc
- the associated implementation report(s)
- `docs/11-agent-reports/*`

## Scope
- phase outcome
- deliverables complete/incomplete
- remaining gaps
- next phase recommendation

## Out of scope
- implementation code
- broad retrospective analysis

## Output requirements
- phase summary
- deliverables status
- blockers
- next phase
- handoff notes

## Report file to create or update
- `docs/11-agent-reports/phase-completion-report.md`

## Memory update requirement
Only if the completed phase changed durable project decisions.

## Done means
- phase handoff is clear and actionable
