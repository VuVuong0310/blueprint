# Module Raw Storage

## Purpose
Persist raw HTML snapshots and their references for debugging and reproducibility.

## Responsibilities
- snapshot path generation
- filesystem writes
- checksum tracking
- snapshot metadata retrieval

## Non-responsibilities
- parsing
- scoring
- delivery

## Interfaces
- raw page records
- storage path configuration

## Inputs
- fetched HTML
- source id
- run id
- url

## Outputs
- snapshot path
- checksum
- storage metadata

## Data model
- snapshot_path
- content_hash
- source_id
- crawl_run_id
- fetched_at

## Config
- storage root
- retention settings later

## Main workflows
- write snapshot
- read snapshot reference
- verify checksum

## Error handling
- filesystem write errors
- path collisions
- invalid filenames

## Observability
- snapshot write success rate
- storage failures

## Security/compliance considerations
- no secrets in snapshot content
- avoid storing sensitive private data

## Test strategy
- path generation tests
- write/read tests

## MVP version
Local filesystem storage only.

## Production version
S3/R2-compatible storage adapter.

## Open questions
- retention policy timing
