# Phase 00 Foundation

## Objective
Establish the repo skeleton, local infrastructure, shared configuration, and the minimal API/worker baseline required for all later phases.

## Why this phase matters
Every later phase depends on stable service boundaries, environment config, and local startup reliability.

## Scope
- repo skeleton
- Docker Compose
- FastAPI health endpoint
- PostgreSQL connectivity
- Redis connectivity
- Alembic migration skeleton
- shared settings and logger

## Out of scope
- crawling logic
- parsing logic
- scoring logic
- dashboard features beyond health checks
- integrations

## Sub-phases
1. Repository layout and environment setup
2. API skeleton and health check
3. Local infrastructure wiring
4. Migration bootstrap
5. Shared config/logging modules

## Deliverables
- local compose stack
- `/health` endpoint
- DB and Redis connection helpers
- Alembic scaffold
- shared settings/logger modules

## Required modules
- module-api
- module-worker
- module-observability

## Dependencies
- Python runtime
- Docker and Docker Compose
- Node.js runtime later for dashboard work

## Step-by-step execution plan
1. Create canonical directories.
2. Define env variables and defaults.
3. Scaffold FastAPI and health endpoint.
4. Add DB and Redis connection helpers.
5. Initialize Alembic conventions.
6. Wire compose services.
7. Verify local startup.

## Engineering tasks
### F0-T01
- Task ID: F0-T01
- Title: Create repo skeleton directories
- Owner role: Backend Architect
- Description: Establish the top-level directory structure for apps, packages, configs, infra, tests, and docs.
- Inputs: CLAUDE.md, PROJECT_MEMORY.md
- Outputs: canonical folder layout
- Files likely touched: root directories only
- Acceptance criteria: directories exist and match the agreed structure
- Test requirements: none
- Dependencies: none
- Estimated complexity: S

### F0-T02
- Task ID: F0-T02
- Title: Scaffold FastAPI app
- Owner role: Backend Architect
- Description: Create the minimal API package and a health endpoint.
- Inputs: product scope, foundation requirements
- Outputs: running API skeleton
- Files likely touched: apps/api/*
- Acceptance criteria: `/health` returns service status
- Test requirements: basic route test
- Dependencies: repo skeleton
- Estimated complexity: M

### F0-T03
- Task ID: F0-T03
- Title: Add shared settings and logger modules
- Owner role: Backend Architect
- Description: Create shared config and structured logging utilities.
- Inputs: environment variables, deployment assumptions
- Outputs: reusable settings/logging foundation
- Files likely touched: packages/shared/*
- Acceptance criteria: settings can load env vars and logger initializes cleanly
- Test requirements: settings unit test
- Dependencies: repo skeleton
- Estimated complexity: M

### F0-T04
- Task ID: F0-T04
- Title: Add PostgreSQL and Redis compose services
- Owner role: DevOps
- Description: Wire local infrastructure for API development and future worker use.
- Inputs: service ports and env template
- Outputs: compose-based local stack
- Files likely touched: docker-compose.yml, .env.example
- Acceptance criteria: Postgres and Redis start with compose
- Test requirements: manual startup validation
- Dependencies: repo skeleton
- Estimated complexity: M

### F0-T05
- Task ID: F0-T05
- Title: Bootstrap Alembic migration structure
- Owner role: Backend Architect
- Description: Create migration scaffolding and conventions for schema evolution.
- Inputs: initial DB strategy
- Outputs: Alembic setup with initial revision placeholder
- Files likely touched: infra/migrations/*
- Acceptance criteria: migration commands can initialize and run
- Test requirements: migration dry-run
- Dependencies: repo skeleton, DB configuration
- Estimated complexity: M

## Risks
- Prematurely locking in a storage abstraction that becomes awkward later.
- Over-abstracting service boundaries before a real use case exists.
- Under-specifying environment variables and causing startup friction.

## Definition of Done
- The repo runs locally via Docker Compose.
- The API exposes a health endpoint.
- PostgreSQL and Redis are reachable.
- Alembic scaffolding exists.
- Shared settings and logging are ready for reuse.

## Handoff notes for implementation agents
Implement the foundation with the smallest possible surface area. Avoid adding business logic, source-specific code, or dashboard features in this phase.
