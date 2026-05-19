# Module API

## Purpose
Expose stable HTTP endpoints for health, sources, runs, items, trends, reports, and queue data.

## Responsibilities
- request validation
- response shaping
- read endpoints
- admin mutation endpoints later

## Non-responsibilities
- crawling
- scoring math
- delivery logic

## Interfaces
- FastAPI routes
- service layer
- repository layer

## Inputs
- HTTP requests
- query filters
- path params

## Outputs
- JSON responses
- HTTP status codes

## Data model
- request DTOs
- response DTOs
- pagination metadata

## Config
- app settings
- API base path
- CORS later if needed

## Main workflows
- health checks
- source lookup
- run lookup
- trend lookup
- report preview

## Error handling
- validation errors
- not found errors
- dependency failures

## Observability
- request logs
- latency
- error rates

## Security/compliance considerations
- avoid leaking secrets in error payloads
- auth can be tightened later

## Test strategy
- endpoint tests
- contract tests
- error path tests

## MVP version
Read-heavy API with health and preview endpoints.

## Production version
Versioned API with auth, pagination, and auditing.

## Open questions
- auth model for admin writes
