# Backend Tasks

```yaml
task_id: B-001
title: Scaffold FastAPI app and health endpoint
role: Backend Architect
phase: 00-foundation
module: module-api
context: Build the minimal API surface required for local validation and future endpoints.
goal: Expose a working health endpoint and app structure.
inputs:
  - CLAUDE.md
  - PROJECT_MEMORY.md
  - api contract overview
outputs:
  - FastAPI app skeleton
  - health endpoint
files:
  - apps/api/*
steps:
  - create app package
  - add router
  - return dependency health payload
acceptance_criteria:
  - GET /health returns ok
  - app starts locally
tests:
  - route test
  - startup smoke test
dependencies:
  - phase 00 foundation docs
notes: Keep the app minimal and avoid business logic.
```
