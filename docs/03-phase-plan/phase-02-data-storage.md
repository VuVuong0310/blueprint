# Phase 02 Data Storage

## Objective
Persist crawl artifacts and parsed content in a durable relational model with filesystem-backed raw snapshots.

## Why this phase matters
Processing, scoring, and reporting all depend on stable, queryable stored data.

## Scope
- crawl run records
- raw_pages table
- content_items table
- filesystem snapshot references
- persistence helpers

## Out of scope
- normalization logic
- scoring logic
- dashboard polish

## Sub-phases
1. Schema design
2. ORM/repository implementation
3. Raw snapshot storage strategy
4. Persistence smoke tests

## Deliverables
- persisted crawl run records
- stored raw HTML references
- stored parsed content items

## Required modules
- module-raw-storage
- module-api
- module-worker

## Dependencies
- Phase 01 Crawler Core
- Phase 00 Foundation

## Step-by-step execution plan
1. Define tables and relationships.
2. Add ORM models or SQLModel equivalents.
3. Implement raw snapshot path generation.
4. Persist crawl run and content item records.
5. Verify retrieval from the database and filesystem.

## Engineering tasks
### F2-T01
- Task ID: F2-T01
- Title: Define crawl persistence schema
- Owner role: Backend Architect
- Description: Specify tables for crawl runs, raw pages, and content items.
- Inputs: crawler output contract
- Outputs: relational data model
- Files likely touched: docs/05-data-design/*
- Acceptance criteria: schema supports provenance and snapshot references
- Test requirements: schema review
- Dependencies: Phase 01 contracts
- Estimated complexity: M

### F2-T02
- Task ID: F2-T02
- Title: Implement raw snapshot path strategy
- Owner role: Backend Architect
- Description: Generate deterministic filesystem paths for saved HTML snapshots.
- Inputs: source id, run id, url
- Outputs: snapshot path
- Files likely touched: packages/shared/*, packages/processing/*
- Acceptance criteria: repeated writes resolve to predictable paths
- Test requirements: path generation test
- Dependencies: F2-T01
- Estimated complexity: S

### F2-T03
- Task ID: F2-T03
- Title: Persist crawl runs and content items
- Owner role: Backend Architect
- Description: Save run metadata, raw pages, and parsed content items.
- Inputs: fetch/parse output
- Outputs: DB rows and snapshot references
- Files likely touched: apps/api/*, apps/worker/*, packages/shared/*
- Acceptance criteria: data can be saved and retrieved with provenance
- Test requirements: persistence integration test
- Dependencies: F2-T01, F2-T02
- Estimated complexity: M

## Risks
- Schema that is too brittle for later source expansion.
- Snapshot storage path drift.
- Duplicate persistence semantics between worker and API.

## Definition of Done
- Crawl runs, raw pages, and content items are persisted.
- Snapshot references are filesystem-backed and deterministic.
- Data retrieval preserves source provenance.

## Handoff notes for implementation agents
Keep the schema simple and durable. Do not introduce derived-processing logic in this phase.
