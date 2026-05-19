# Phase 03 Processing Pipeline

## Objective
Normalize, dedupe, and prepare content items for scoring and clustering.

## Why this phase matters
The scoring layer needs clean, canonical items rather than noisy raw crawl output.

## Scope
- URL normalization
- text normalization
- date/language normalization
- content hash generation
- deduplication rules
- keyword extraction
- basic clustering inputs

## Out of scope
- Trend score tuning
- Report rendering
- Slack delivery

## Sub-phases
1. Canonicalization rules
2. Deduplication strategy
3. Keyword extraction
4. Cluster input preparation

## Deliverables
- Normalized content records
- Deduplicated item set
- Processing outputs ready for scoring

## Required modules
- module-processing
- module-crawler-core for source metadata alignment
- module-raw-storage

## Dependencies
- Phase 01 Crawler Core
- Phase 02 Data Storage

## Step-by-step execution plan
1. Define canonical fields and normalization rules.
2. Implement content hashing and duplicate detection.
3. Add keyword extraction.
4. Prepare cluster-ready records.
5. Validate processing on saved crawl fixtures.

## Engineering tasks
### F3-T01
- Task ID: F3-T01
- Title: Define canonical item normalization contract
- Owner role: Data Pipeline Engineer
- Description: Specify URL, text, date, and language normalization rules.
- Inputs: raw content item shape
- Outputs: normalization contract
- Files likely touched: packages/processing/*, docs/05-data-design/*
- Acceptance criteria: canonical fields are clearly defined
- Test requirements: rule tests
- Dependencies: Phase 02
- Estimated complexity: M

### F3-T02
- Task ID: F3-T02
- Title: Implement dedupe and content hash logic
- Owner role: Data Pipeline Engineer
- Description: Create deterministic deduplication based on canonical content hash and source metadata.
- Inputs: normalized records
- Outputs: unique item set
- Files likely touched: packages/processing/*
- Acceptance criteria: duplicates collapse predictably
- Test requirements: unit tests for duplicate cases
- Dependencies: F3-T01
- Estimated complexity: M

### F3-T03
- Task ID: F3-T03
- Title: Add keyword extraction step
- Owner role: Data Pipeline Engineer
- Description: Extract keywords/tokens for later clustering and scoring.
- Inputs: normalized text
- Outputs: keyword features
- Files likely touched: packages/processing/*
- Acceptance criteria: extracted keywords are reproducible on fixture input
- Test requirements: fixture test
- Dependencies: F3-T01
- Estimated complexity: S

### F3-T04
- Task ID: F3-T04
- Title: Prepare cluster input payloads
- Owner role: Data Pipeline Engineer
- Description: Shape processed items into cluster-ready records.
- Inputs: deduped records and keywords
- Outputs: cluster input model
- Files likely touched: packages/processing/*
- Acceptance criteria: scoring layer can consume the output without transformation
- Test requirements: shape validation test
- Dependencies: F3-T02, F3-T03
- Estimated complexity: S

## Risks
- Over-normalization that removes useful signal.
- Under-normalization that leaves duplicate noise in scoring.
- Keyword extraction that is too brittle across source types.

## Definition of Done
- Crawl items are normalized and deduplicated.
- Keyword features are available.
- Scoring can consume the processed output directly.

## Handoff notes for implementation agents
Keep the processing rules deterministic and testable. Avoid introducing ML/LLM dependencies here.
