# Phase 01 Crawler Core

## Objective
Build the first reliable source ingestion path and the source registry needed to crawl public trend signals safely.

## Why this phase matters
The product only becomes useful once it can collect real public evidence from a repeatable source pipeline.

## Scope
- Source registry
- Scrapling fetcher wrapper
- Parser template system
- Test crawl command
- Initial Hacker News source support
- Raw page capture hooks

## Out of scope
- Trend scoring
- Full dashboard
- LLM insight generation
- Large source expansion

## Sub-phases
1. Source registry design
2. Fetcher wrapper implementation
3. Parser template loading
4. Test crawl execution path
5. First source integration

## Deliverables
- Source registry definition
- Fetch/parse execution path
- One working source crawl
- Test crawl command
- Raw page artifact storage hook

## Required modules
- module-crawler-core
- module-source-registry
- module-parser-layer
- module-raw-storage
- module-compliance

## Dependencies
- Phase 00 Foundation
- Source list and compliance checklist

## Step-by-step execution plan
1. Define source metadata contract.
2. Implement fetcher wrapper around Scrapling.
3. Add parser template loading.
4. Create a test crawl command for one source.
5. Store raw HTML snapshot references.
6. Validate compliance metadata for the source.

## Engineering tasks
### F1-T01
- Task ID: F1-T01
- Title: Define source registry schema
- Owner role: Crawler Engineer
- Description: Specify the metadata structure for source definitions and compliance fields.
- Inputs: MVP source list
- Outputs: registry contract
- Files likely touched: configs/sources.yaml, packages/shared/*
- Acceptance criteria: registry can describe source type, URL, parser, and compliance metadata
- Test requirements: schema validation test
- Dependencies: foundation
- Estimated complexity: M

### F1-T02
- Task ID: F1-T02
- Title: Build Scrapling fetcher wrapper
- Owner role: Crawler Engineer
- Description: Wrap scraping/fetch logic behind a reusable interface with rate-limit awareness.
- Inputs: registry contract
- Outputs: fetch result model
- Files likely touched: packages/crawler_core/*
- Acceptance criteria: wrapper can fetch a public page and return response metadata
- Test requirements: unit test with mocked response
- Dependencies: F1-T01
- Estimated complexity: M

### F1-T03
- Task ID: F1-T03
- Title: Add parser template system
- Owner role: Crawler Engineer
- Description: Create template-based parsing for source-specific item extraction.
- Inputs: fetch result model
- Outputs: parsed content items
- Files likely touched: packages/crawler_core/*
- Acceptance criteria: source-specific parser can extract structured fields from saved HTML
- Test requirements: fixture-based parser test
- Dependencies: F1-T02
- Estimated complexity: M

### F1-T04
- Task ID: F1-T04
- Title: Implement test crawl command
- Owner role: Backend Architect
- Description: Add a command that executes one source crawl end to end for verification.
- Inputs: source registry, fetcher, parser
- Outputs: crawl run artifact and parsed preview
- Files likely touched: apps/worker/* or apps/api/*
- Acceptance criteria: command runs one source crawl and prints/saves parsed output
- Test requirements: integration test or command smoke test
- Dependencies: F1-T02, F1-T03
- Estimated complexity: M

### F1-T05
- Task ID: F1-T05
- Title: Add raw snapshot storage hook
- Owner role: Data Pipeline Engineer
- Description: Persist raw HTML artifact references for debugging and traceability.
- Inputs: fetch output
- Outputs: raw snapshot path metadata
- Files likely touched: packages/shared/*, packages/reporting/*
- Acceptance criteria: each crawl can write a raw snapshot reference
- Test requirements: filesystem write/read test
- Dependencies: foundation
- Estimated complexity: M

## Risks
- Source layout changes causing parser fragility.
- Underdefined compliance metadata allowing unsafe sources.
- Overcoupling fetch and parse logic.

## Definition of Done
- One public source can be crawled end to end.
- Raw snapshot references are stored.
- Parser templates are configurable.
- Source compliance metadata is explicit.

## Handoff notes for implementation agents
Keep the crawler pipeline source-specific but contract-driven. Prefer deterministic parsing over broad generic extraction.
