# Health API

## Endpoint list
- `GET /health`
- `GET /health/ready`
- `GET /health/live`

## Request shape
- none

## Response shape
- service status
- dependency status
- timestamp

## Error cases
- dependency unavailable
- service degraded

## Auth assumptions
- public in private deployment if needed

## Pagination/filtering where relevant
- none

## MVP vs later version
- MVP: simple readiness and liveness checks
- Later: richer subsystem health and source health breakdown
