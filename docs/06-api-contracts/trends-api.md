# Trends API

## Endpoint list
- `GET /trends`
- `GET /trends/{trend_id}`

## Request shape
- filters by date, score, niche, source

## Response shape
- trend cluster
- score breakdown
- evidence list
- recommendation summary

## Error cases
- trend not found
- invalid filters

## Auth assumptions
- read-only in MVP private deployment

## Pagination/filtering where relevant
- sort by score desc
- filter by niche and source diversity

## MVP vs later version
- MVP: top ranked trends with evidence
- Later: richer trend exploration and comparisons
