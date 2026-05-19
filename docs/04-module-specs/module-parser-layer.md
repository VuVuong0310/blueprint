# Module Parser Layer

## Purpose
Convert fetched HTML into structured items using source-specific templates.

## Responsibilities
- parse source pages
- map fields into a structured item contract
- keep source-specific extraction deterministic

## Non-responsibilities
- fetch transport
- dedupe logic
- scoring

## Interfaces
- fetched HTML input
- parser template registry
- parsed item output

## Inputs
- HTML snapshot
- source parser key

## Outputs
- content item candidates
- parse diagnostics

## Data model
- title
- url
- summary
- published_at
- author if available
- tags if available

## Config
- parser templates
- field extraction selectors

## Main workflows
- select parser template
- extract structured fields
- emit parse warnings

## Error handling
- missing selectors
- markup drift
- empty extraction results

## Observability
- parse success rate
- field coverage
- template failures

## Security/compliance considerations
- do not extract private data
- preserve source provenance

## Test strategy
- HTML fixture tests
- parser regression tests

## MVP version
One template per initial source.

## Production version
Template library with source evolution support.

## Open questions
- how much generic parsing should supplement source-specific rules
