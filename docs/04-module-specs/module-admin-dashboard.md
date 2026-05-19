# Module Admin Dashboard

## Purpose
Provide a simple operational interface for sources, runs, trends, reports, and queue items.

## Responsibilities
- render operator views
- fetch API data
- show source health and compliance
- show report preview

## Non-responsibilities
- business logic
- background job execution
- direct database writes

## Interfaces
- Next.js UI routes
- typed API client
- shared components

## Inputs
- API responses
- user navigation

## Outputs
- dashboard views
- forms for source editing later

## Data model
- sources list
- run summaries
- trend cards or tables
- queue items
- report preview body

## Config
- API base URL
- route structure
- UI component library

## Main workflows
- inspect source health
- inspect crawl runs
- review trends
- preview report
- inspect content queue

## Error handling
- loading states
- API failures
- empty data states

## Observability
- frontend error logging
- page performance metrics

## Security/compliance considerations
- admin-only access later
- avoid exposing secrets in UI

## Test strategy
- component tests
- page integration tests
- API client contract tests

## MVP version
Simple, data-dense operational dashboard.

## Production version
More robust workflows, filters, and access control.

## Open questions
- auth model for dashboard users
