# Module Source Registry

## Purpose
Define and validate crawl targets, schedules, and compliance metadata.

## Responsibilities
- source definitions
- parser key mapping
- schedule settings
- compliance metadata validation

## Non-responsibilities
- crawl execution
- parsing logic
- score tuning

## Interfaces
- YAML config files
- admin source views later
- compliance checks

## Inputs
- source metadata
- competitor metadata

## Outputs
- validated source records
- scheduling hints

## Data model
- id
- name
- url
- source type
- parser key
- schedule
- compliance fields

## Config
- `configs/sources.yaml`
- `configs/competitors.yaml`
- `configs/niches.yaml`

## Main workflows
- register source
- validate compliance fields
- resolve parser key

## Error handling
- invalid url
- missing compliance fields
- unsupported source type

## Observability
- registry validation errors
- source coverage count

## Security/compliance considerations
- block unsafe or private sources
- store review metadata explicitly

## Test strategy
- config schema tests
- validation tests

## MVP version
YAML-driven registry.

## Production version
Hybrid registry with database-backed admin edits.

## Open questions
- final balance between YAML and DB source management
