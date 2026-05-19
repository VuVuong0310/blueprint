# Runs API

## Endpoint list
- `GET /runs`
- `GET /runs/{run_id}`

## Request shape
- filters by source, status, date range

## Response shape
- run summary
- source info
- job status
- timing
- error message if failed

## Error cases
- run not found
- invalid filters

## Auth assumptions
- read-only in MVP private deployment

## Pagination/filtering where relevant
- cursor or page-based pagination later
- filter by source and status now

## MVP vs later version
- MVP: inspect latest crawl runs
- Later: deep run timeline and replay support
