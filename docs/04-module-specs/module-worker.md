# Module Worker

## Purpose
Run scheduled jobs for crawling, processing, scoring, and reporting.

## Responsibilities
- Execute background jobs
- Call crawler, processing, and reporting modules
- Track job status and failures
- Support scheduled and manual runs

## Non-responsibilities
- Exposing public HTTP endpoints
- Persisting business state directly without repositories

## Interfaces
- Job queue or scheduler
- Internal service calls
- Run status records

## Inputs
- job payloads
- schedule triggers
- source registry entries

## Outputs
- crawl runs
- processed items
- scored trends
- report artifacts

## Data model
- job id
- job type
- source id
- run id
- status
- retry count
- timestamps

## Config
- worker concurrency
- queue backend
- schedule config
- retry policy

## Main workflows
- scheduled crawl job
- source test crawl
- processing job
- scoring job
- report generation job

## Error handling
- retries with bounded backoff
- explicit failure records
- partial-failure visibility

## Observability
- job duration
- job failure reason
- source correlation

## Security/compliance considerations
- avoid executing jobs for disallowed sources
- do not log secrets

## Test strategy
- job execution tests
- scheduler smoke tests
- retry/failure tests

## MVP version
Single worker process running scheduled crawl and report jobs.

## Production version
Scalable worker fleet with robust queueing, retries, and telemetry.

## Open questions
- RQ vs Celery
- schedule cadence per source type
