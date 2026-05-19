# Reports API

## Endpoint list
- `GET /reports`
- `GET /reports/{report_id}`
- `GET /reports/latest`

## Request shape
- report date filter
- delivery status filter

## Response shape
- report metadata
- markdown body
- top recommendations
- delivery status

## Error cases
- report not found
- latest report missing

## Auth assumptions
- read-only in private MVP

## Pagination/filtering where relevant
- filter by date and delivery status

## MVP vs later version
- MVP: preview latest report and history
- Later: report versioning and delivery audit trails
