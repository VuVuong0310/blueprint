# How to Use This Prompt Kit

This folder contains copy-paste-ready prompts for multiple coding agents working on Content Trend OS.

## Recommended workflow
1. Start with a phase prompt for planning and coordination.
2. Run the related slice prompt for actual implementation.
3. Use module prompts for focused subsystem work.
4. Run the matching review prompt after each slice or phase.
5. Use fix prompts only for verified test or review failures.
6. Use status report prompts for operator-facing progress updates.

## Execution rules
- Do not assign overlapping file ownership to multiple agents.
- Prefer one phase, one slice, or one module per agent window.
- Read only the docs named in each prompt.
- Inspect the repo before editing.
- Keep diffs minimal.
- Update `PROJECT_MEMORY.md` only for durable decisions.
- Never create secrets in the repo.
- Stop and report blockers if prerequisites are missing.

## Output expectations
Every implementation agent must create a report under `docs/11-agent-reports/` using the shared report format.

## Recommended sequencing
- Phase prompt for coordination
- Slice prompt for implementation
- Review prompt for quality gate
- Fix prompt only if needed
- Status report prompt for operator summary

## Parallel execution
You can run prompts in parallel only when their owned files and dependencies do not overlap.

## Sequential execution
Run sequentially when a task depends on completed schema, API, or shared module contracts.
