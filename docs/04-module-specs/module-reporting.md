# Module Reporting

## Purpose
Convert scored trends into daily Markdown reports and report artifacts.

## Responsibilities
- report assembly
- markdown rendering
- preview artifact generation
- queue seed suggestions

## Non-responsibilities
- crawling
- scoring math
- dashboard routing

## Interfaces
- scored trend inputs
- report preview API
- delivery adapters

## Inputs
- trends
- evidence
- report config

## Outputs
- markdown body
- report metadata
- delivery payloads

## Data model
- report id
- report date
- generated body
- selected trends
- delivery status

## Config
- report sections
- content limits
- output format rules

## Main workflows
- generate daily report
- preview report body
- prepare delivery payload

## Error handling
- missing trends
- renderer errors
- delivery failures

## Observability
- report generation status
- generation duration
- delivery success/failure

## Security/compliance considerations
- avoid sensitive data in reports
- preserve evidence links

## Test strategy
- report rendering tests
- preview API tests
- delivery payload tests

## MVP version
Markdown-first report generation.

## Production version
Multi-channel reporting with templates and scheduling.

## Open questions
- report layout and section ordering
