# Jobs API

## Endpoint list
- `GET /jobs`
- `GET /jobs/{job_id}`
- `POST /jobs/test-crawl`

## Request shape
- job type
- source id
- optional schedule override

## Response shape
- job status
- timestamps
- failure details

## Error cases
- invalid source id
- job not found
- job rejected due to compliance block

## Auth assumptions
- private MVP only or admin-auth later

## Pagination/filtering where relevant
- filter by job type, source, status

## MVP vs later version
- MVP: inspect and trigger test crawl jobs
- Later: richer orchestration controls
