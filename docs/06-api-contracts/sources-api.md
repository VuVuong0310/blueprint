# Sources API

## Endpoint list
- `GET /sources`
- `GET /sources/{source_id}`
- `POST /sources`
- `PATCH /sources/{source_id}`

## Request shape
- source metadata
- compliance fields
- schedule fields

## Response shape
- source record
- health/compliance summary

## Error cases
- invalid URL
- missing compliance fields
- source not found

## Auth assumptions
- read endpoints may be public in private MVP
- write endpoints should later require admin auth

## Pagination/filtering where relevant
- filter by active, type, niche

## MVP vs later version
- MVP: basic CRUD and validation
- Later: audit history and richer filters
