# Niches API

## Endpoint list
- `GET /niches`
- `GET /niches/{niche_id}`
- `POST /niches`
- `PATCH /niches/{niche_id}`

## Request shape
- niche name
- keyword set
- priority
- enabled flag

## Response shape
- niche record
- associated keywords
- status

## Error cases
- niche not found
- invalid payload

## Auth assumptions
- private MVP read-only may be public
- write endpoints should later require admin auth

## Pagination/filtering where relevant
- filter by enabled state

## MVP vs later version
- MVP: niche config management for scoring and filtering
- Later: richer segmentation and audience mapping
