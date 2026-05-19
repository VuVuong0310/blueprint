# Agent Operating Rules

## General coding rules
- Read the prompt-specific docs first.
- Inspect the existing repo before editing.
- Keep the diff minimal.
- Do not perform unrelated refactors.
- Do not create secrets.
- Do not bypass login, paywalls, robots, or access controls.
- Stop and report blockers if dependencies are missing.

## Branching and worktree recommendation
- Prefer one task per branch or worktree.
- If multiple agents are active, isolate work by phase, module, or slice.
- Do not have two agents edit the same files unless explicitly coordinated.

## File ownership rules
- Each prompt must declare the files/modules it owns.
- Agents must avoid touching outside their declared scope.
- Shared files such as `PROJECT_MEMORY.md` should be updated only if the task explicitly requires it.

## Multi-agent collision rules
- Avoid overlapping scope.
- If overlap is unavoidable, coordinate order and file ownership first.
- Sequential tasks: foundation before ingestion, schema before API contracts, processing before scoring, scoring before reporting.
- Safe parallel tasks: documentation cleanup, non-overlapping module docs, isolated slice work once shared contracts are stable.

## Testing rules
- Run relevant tests for the changed area.
- If tests cannot run, explain why and include the exact blocker.
- Do not claim success without test evidence or a clear reason tests were unavailable.

## Report rules
- Every implementation agent must write a report under `docs/11-agent-reports/`.
- Reports must use the shared report format.
- Reports must include files changed, commands run, tests run, results, blockers, decisions, and next task.

## Memory rules
- Update `PROJECT_MEMORY.md` only for durable architecture or progress changes.
- Do not duplicate transient debugging notes.
- Do not store secrets or credentials.

## Security and compliance rules
- No destructive commands without asking first.
- No database reset unless explicitly approved.
- No secret generation in repo.
- No scraping of private/login/paywalled sources.
- Respect robots.txt, ToS, and rate limits.

## Stop conditions
Stop immediately and report when:
- required docs are missing
- the task conflicts with another agent's file ownership
- a dependency is not implemented yet
- test failures indicate a broader issue outside the task scope
- a destructive action would be required

## Escalation format
When blocked, report:
- blocker
- dependency missing
- files affected
- recommended next action
- whether another agent must go first
