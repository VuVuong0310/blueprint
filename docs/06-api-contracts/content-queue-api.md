# Content Queue API

## Endpoint list
- `GET /content-queue`
- `GET /content-queue/{queue_item_id}`
- `PATCH /content-queue/{queue_item_id}`

## Request shape
- status updates
- priority updates later

## Response shape
- queue item details
- linked trend evidence
- status metadata

## Error cases
- queue item not found
- invalid status transition

## Auth assumptions
- read/write admin only later

## Pagination/filtering where relevant
- filter by status, priority, trend

## MVP vs later version
- MVP: inspect queue items and update basic status
- Later: workflow automation and assignments
