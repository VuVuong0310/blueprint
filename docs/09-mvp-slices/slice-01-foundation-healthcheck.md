# Slice 01 Foundation Healthcheck

## Goal
Create the minimum infrastructure needed to run and validate the project locally.

## Scope
- FastAPI app skeleton
- `/health` endpoint
- PostgreSQL connection
- Redis connection
- Docker Compose
- shared settings/logger

## Acceptance criteria
- API starts locally
- health endpoint returns ok
- Postgres and Redis are reachable
- compose stack starts without manual hacks

## Dependencies
- none beyond environment setup

## Implementation notes
- keep the slice minimal
- no business logic
- no source crawling yet
