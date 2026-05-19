# Module Observability

## Purpose
Provide logs, metrics, and diagnostics to understand crawl and pipeline health.

## Responsibilities
- structured logging
- runtime diagnostics
- timing and error visibility
- source health indicators

## Non-responsibilities
- business data storage
- report rendering

## Interfaces
- services and workers
- health endpoints
- operator views

## Inputs
- service events
- job events
- failure events

## Outputs
- logs
- metrics
- health summaries

## Data model
- request id
- run id
- source id
- job status
- timestamps

## Config
- log level
- correlation fields
- metric naming conventions

## Main workflows
- emit step logs
- track failures
- summarize source health

## Error handling
- logging failures should not break execution
- missing correlation ids should be explicit

## Observability
- this module owns observability concerns

## Security/compliance considerations
- redact secrets
- avoid logging sensitive content

## Test strategy
- log format tests
- health summary tests

## MVP version
Structured logs and basic health visibility.

## Production version
Metrics and tracing stack integration.

## Open questions
- exact metrics backend later
