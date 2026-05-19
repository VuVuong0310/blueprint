# Module Compliance

## Purpose
Track source compliance metadata and enforce safe crawling boundaries.

## Responsibilities
- record robots review status
- record ToS review status
- record rate limit settings
- flag prohibited source types

## Non-responsibilities
- legal counsel replacement
- crawling implementation

## Interfaces
- source registry
- operator views
- crawl eligibility checks

## Inputs
- source metadata
- compliance checklist fields

## Outputs
- compliance status
- eligibility decision

## Data model
- source id
- robots reviewed
- tos reviewed
- login prohibited
- paywall prohibited
- rate limit
- personal data notes

## Config
- compliance checklist requirements

## Main workflows
- validate source on registration
- check source before crawl
- surface compliance status

## Error handling
- missing checklist fields
- unsafe source definitions

## Observability
- compliance violations
- blocked crawls

## Security/compliance considerations
- do not crawl disallowed content
- require explicit metadata for public-source confirmation

## Test strategy
- validation tests
- blocked-source tests

## MVP version
Static compliance flags in source registry.

## Production version
Audit-backed compliance workflow.

## Open questions
- how compliance review is recorded over time
