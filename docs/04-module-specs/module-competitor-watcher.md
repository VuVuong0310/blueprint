# Module Competitor Watcher

## Purpose
Track competitor websites and surface meaningful changes as trend evidence.

## Responsibilities
- crawl competitor pages
- detect meaningful changes
- store change events
- feed change evidence into scoring

## Non-responsibilities
- exhaustive page archiving
- full diff UX
- direct content recommendations

## Interfaces
- competitor registry
- fetcher wrapper
- change event model

## Inputs
- competitor source definitions
- fetched HTML snapshots

## Outputs
- change events
- evidence records

## Data model
- competitor id
- page url
- previous hash
- current hash
- change summary

## Config
- competitor watch schedule
- change thresholds

## Main workflows
- fetch competitor page
- compare against previous snapshot
- emit change event

## Error handling
- noisy change detection
- missing baseline snapshot
- fetch failures

## Observability
- changed pages count
- false-positive rate
- freshness of competitor data

## Security/compliance considerations
- respect robots and ToS
- avoid login or access-control bypass

## Test strategy
- diff fixture tests
- change detection tests

## MVP version
Lightweight page-change monitoring for a few competitors.

## Production version
Broader change intelligence with refined signal filtering.

## Open questions
- change significance thresholds
