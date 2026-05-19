# DevOps Tasks

```yaml
task_id: D-001
title: Create local Docker Compose stack
role: DevOps
phase: 00-foundation
module: module-worker
context: Provide local infrastructure for API, worker, Postgres, and Redis.
goal: Enable a one-command local dev environment.
inputs:
  - env template
  - service requirements
outputs:
  - docker-compose stack
files:
  - docker-compose.yml
  - .env.example
steps:
  - define services
  - expose ports
  - wire environment variables
acceptance_criteria:
  - stack starts successfully with API, Postgres, and Redis
tests:
  - manual compose startup smoke test
dependencies:
  - phase 00 foundation planning
doc: do not add production orchestration yet.
```
