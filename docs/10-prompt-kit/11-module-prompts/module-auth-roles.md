# Module Prompt: Auth Roles

You are acting as a senior backend architect.

## Role
Auth roles implementation agent.

## Objective
Define minimal role and access assumptions without building a full auth system unless required.

## Docs/files to read
- `CLAUDE.md`
- `PROJECT_MEMORY.md`
- `docs/04-module-specs/module-auth-roles.md`
- relevant dashboard and API docs

## Scope
- role definitions
- permission boundaries
- admin/operator assumptions

## Out of scope
- full identity provider integration unless explicitly needed
- broad auth refactors
- unrelated security work

## Files/modules likely touched
- docs only or minimal shared auth config if required

## Implementation steps
1. Read the required docs first.
2. Inspect current access assumptions before editing.
3. Keep role definitions minimal.
4. Add tests or validation if code is introduced.
5. Run tests or explain why they cannot run.
6. Create a report under `docs/11-agent-reports/`.
7. Update `PROJECT_MEMORY.md` only with durable changes.

## Test requirements
- permission matrix review or tests if implemented

## Acceptance criteria
- role assumptions are explicit
- report file is created
- memory is updated

## Report file to create or update
- `docs/11-agent-reports/module-auth-roles-report.md`

## Handoff notes
- note whether the MVP requires enforced auth or just role assumptions

## Memory update requirement
Update `PROJECT_MEMORY.md` only with durable access-control decisions.

## Done means
- role boundaries are documented and actionable
- report and memory updates are complete
