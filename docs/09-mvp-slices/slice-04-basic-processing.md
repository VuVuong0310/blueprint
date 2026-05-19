# Slice 04 Basic Processing

## Goal
Normalize and deduplicate stored content items.

## Scope
- URL normalization
- text normalization
- date normalization
- language normalization
- content hash
- dedupe
- keyword extraction

## Acceptance criteria
- duplicates are removed deterministically
- normalized items are produced from fixtures
- keyword extraction works on sample data

## Dependencies
- content storage slice

## Implementation notes
- deterministic logic only
- keep rules explainable
