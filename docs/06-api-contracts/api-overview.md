# API Overview

## Principles
- Read-heavy MVP API
- Stable response shapes
- Evidence-first payloads
- Simple pagination and filtering

## Auth assumptions
- MVP may run with minimal auth in private deployment
- Admin mutations should later require explicit auth

## Shared response conventions
- `data`
- `error`
- `meta`

## Shared error patterns
- 400 validation error
- 401 unauthorized
- 403 forbidden
- 404 not found
- 409 conflict
- 500 unexpected failure

## Endpoint groups
- health
- sources
- niches
- jobs
- runs
- items
- trends
- reports
- content queue

## Later version additions
- richer filtering
- paging cursors
- auth scopes
- audit history
