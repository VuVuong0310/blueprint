# Module Integrations

## Purpose
Deliver reports and signals to external tools such as Slack, Notion, and email.

## Responsibilities
- outbound message formatting
- webhook delivery
- status capture
- adapter isolation

## Non-responsibilities
- scoring
- crawling
- UI rendering

## Interfaces
- Slack webhook
- Notion API later
- email sender later

## Inputs
- report payloads
- integration config

## Outputs
- delivery events
- success/failure status

## Data model
- integration name
- status
- payload id
- delivered_at

## Config
- webhook URLs
- tokens
- sender settings

## Main workflows
- send report to Slack
- prepare future adapter hooks

## Error handling
- webhook failure
- timeout
- invalid config

## Observability
- delivery status
- failure reason

## Security/compliance considerations
- secrets managed via env only
- do not log tokens

## Test strategy
- mocked webhook tests
- config validation tests

## MVP version
Slack webhook sender.

## Production version
Multi-channel integration platform with retries and audit history.

## Open questions
- priority between Slack, Notion, and email
