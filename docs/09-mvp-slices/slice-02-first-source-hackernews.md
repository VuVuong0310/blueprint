# Slice 02 First Source Hacker News

## Goal
Crawl Hacker News end to end and save raw snapshots plus parsed items.

## Scope
- source registry entry
- fetcher wrapper
- parser template
- test crawl command
- raw page storage
- parsed item preview

## Acceptance criteria
- Hacker News crawl runs successfully
- raw HTML is stored
- parsed items are produced
- source compliance metadata is present

## Dependencies
- foundation slice

## Implementation notes
- deterministic parser first
- avoid generic scraping patterns
