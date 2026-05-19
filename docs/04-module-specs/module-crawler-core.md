# Module Crawler Core

## Purpose
Fetch public source pages and transform them into source-specific parseable inputs.

## Responsibilities
- HTTP fetching via Scrapling
- source-specific parser invocation
- rate limit awareness
- raw snapshot capture hooks

## Non-responsibilities
- scoring
- reporting
- queue management

## Interfaces
- source registry
- parser templates
- raw storage hooks

## Inputs
- source definition
- crawl job payload

## Outputs
- fetch result
- parse input payload
- crawl metadata

## Data model
- source id
- url
- response metadata
- fetch timestamp
- snapshot path

## Config
- rate limits
- parser key
- fetch timeout

## Main workflows
- fetch page
- save raw HTML reference
- parse source-specific fields

## Error handling
- timeouts
- non-200 responses
- parser failures

## Observability
- fetch duration
- status code distribution
- parser success rate

## Security/compliance considerations
- respect robots and ToS
- avoid login or paywall bypass

## Test strategy
- mocked fetch tests
- parser fixture tests
- source smoke tests

## MVP version
One-source fetch and parse path.

## Production version
Multi-source resilient crawling with retries and health metrics.

## Open questions
- which fetch abstraction will be easiest to test
