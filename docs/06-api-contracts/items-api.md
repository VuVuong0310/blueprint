# Items API

## Endpoint list
- `GET /items`
- `GET /items/{item_id}`

## Request shape
- source filters
- date filters
- dedupe status filters

## Response shape
- content item fields
- provenance metadata
- raw snapshot reference

## Error cases
- item not found
- invalid filter values

## Auth assumptions
- read-only in private MVP

## Pagination/filtering where relevant
- page or cursor pagination
- filter by source, date, hash

## MVP vs later version
- MVP: browse parsed items
- Later: richer full-text and search filters
