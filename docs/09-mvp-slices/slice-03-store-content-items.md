# Slice 03 Store Content Items

## Goal
Persist crawl outputs in a reusable database model.

## Scope
- crawl run records
- raw pages
- content items
- filesystem snapshot references

## Acceptance criteria
- crawl outputs can be stored and retrieved
- content items retain provenance
- snapshot paths are deterministic

## Dependencies
- foundation slice
- first source slice

## Implementation notes
- keep write paths idempotent
- make retrieval simple for later processing
