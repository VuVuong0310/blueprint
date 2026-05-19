# Phase 10 Hardening and Observability

## Objective
Make the system reliable, debuggable, and safe to operate on a daily schedule.

## Why this phase matters
A daily-running intelligence system needs visibility into failures, crawl quality, and source compliance.

## Scope
- structured logging
- metrics and traces
- retry/backoff conventions
- source compliance records
- health dashboards and alerts
- run-level diagnostics

## Out of scope
- Large-scale distributed observability platform
- Complex SRE automation

## Sub-phases
1. Logging and diagnostics
2. Retry/backoff patterns
3. Compliance visibility
4. Operational reporting

## Deliverables
- Observable crawl and processing pipeline
- Compliance-aware source management
- Failure diagnostics for operators

## Required modules
- module-observability
- module-compliance
- module-worker
- module-api

## Dependencies
- All prior delivery phases

## Step-by-step execution plan
1. Standardize structured logs.
2. Add metrics for crawl, parse, and report steps.
3. Capture retries and failures explicitly.
4. Expose compliance and health status.
5. Verify operators can diagnose failing sources quickly.

## Engineering tasks
### F10-T01
- Task ID: F10-T01
- Title: Standardize structured logging
- Owner role: Backend Architect
- Description: Define logging fields and conventions across services.
- Inputs: service events
- Outputs: structured logs
- Files likely touched: packages/shared/*
- Acceptance criteria: logs include run/source correlation fields
- Test requirements: logging format test
- Dependencies: Phase 00
- Estimated complexity: M

### F10-T02
- Task ID: F10-T02
- Title: Add crawl and processing observability hooks
- Owner role: Worker Engineer
- Description: Emit step-level success/failure and timing data.
- Inputs: job execution events
- Outputs: metrics and diagnostics
- Files likely touched: apps/worker/*, packages/shared/*
- Acceptance criteria: failures and timings are visible for each step
- Test requirements: instrumentation test
- Dependencies: prior phases
- Estimated complexity: M

### F10-T03
- Task ID: F10-T03
- Title: Add source compliance visibility
- Owner role: Crawler Engineer
- Description: Track source compliance metadata and surface it in operator workflows.
- Inputs: source registry
- Outputs: compliance records
- Files likely touched: configs/*.yaml, apps/api/*
- Acceptance criteria: each source has compliance metadata available to operators
- Test requirements: schema validation test
- Dependencies: Phase 01
- Estimated complexity: S

## Risks
- Observability added too late to diagnose source issues.
- Metrics that are too coarse to isolate crawl failures.
- Compliance metadata becoming optional instead of required.

## Definition of Done
- Failures are diagnosable.
- Crawl runs have structured telemetry.
- Source compliance state is visible.

## Handoff notes for implementation agents
This phase should make daily operations safe and understandable. Favor simple, explicit diagnostics over complex observability platforms.
