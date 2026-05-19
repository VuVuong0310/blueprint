# Phase 04 Trend Scoring

## Objective
Cluster processed items into trends and rank them with explainable scores and evidence.

## Why this phase matters
The MVP value is the recommendation engine, not just the ingestion pipeline.

## Scope
- trend clustering inputs
- scoring model
- evidence selection
- trend_items and trend_clusters persistence
- /trends API

## Out of scope
- advanced ML ranking
- complex dashboard analytics
- auto-publishing

## Sub-phases
1. cluster preparation
2. scoring formula definition
3. evidence ranking
4. API exposure

## Deliverables
- ranked trend clusters
- evidence-backed trend items
- trends API endpoint

## Required modules
- module-trend-scoring
- module-processing
- module-api

## Dependencies
- Phase 03 Processing Pipeline
- Phase 02 Data Storage

## Step-by-step execution plan
1. Define cluster and score inputs.
2. Implement explainable scoring weights.
3. Rank evidence per trend.
4. Persist trend and trend-item records.
5. Expose trends through the API.

## Engineering tasks
### F4-T01
- Task ID: F4-T01
- Title: Define scoring inputs and weights
- Owner role: Data Pipeline Engineer
- Description: Specify the scoring formula and explainable components.
- Inputs: processed items and cluster features
- Outputs: scoring contract
- Files likely touched: packages/trend_scoring/*, docs/05-data-design/*
- Acceptance criteria: scoring components are explicit and configurable
- Test requirements: formula tests
- Dependencies: Phase 03
- Estimated complexity: M

### F4-T02
- Task ID: F4-T02
- Title: Implement trend cluster scoring
- Owner role: Data Pipeline Engineer
- Description: Compute and persist scores for candidate trend clusters.
- Inputs: cluster-ready records
- Outputs: scored trend clusters
- Files likely touched: packages/trend_scoring/*
- Acceptance criteria: scores are reproducible on fixtures
- Test requirements: scoring unit tests
- Dependencies: F4-T01
- Estimated complexity: M

### F4-T03
- Task ID: F4-T03
- Title: Rank evidence per trend
- Owner role: Data Pipeline Engineer
- Description: Select the strongest supporting items for each trend cluster.
- Inputs: scored clusters and items
- Outputs: ranked evidence list
- Files likely touched: packages/trend_scoring/*
- Acceptance criteria: each trend has explainable evidence ordering
- Test requirements: ranking tests
- Dependencies: F4-T02
- Estimated complexity: M

### F4-T04
- Task ID: F4-T04
- Title: Expose trends API
- Owner role: Backend Architect
- Description: Publish ranked trends with evidence through a read API.
- Inputs: scored trend records
- Outputs: `/trends` endpoint
- Files likely touched: apps/api/*
- Acceptance criteria: API returns top trends with evidence and score breakdowns
- Test requirements: endpoint contract test
- Dependencies: F4-T02, F4-T03
- Estimated complexity: M

## Risks
- Score opacity that makes recommendations hard to trust.
- Weak evidence selection causing low-quality top recommendations.
- Clustering that collapses unrelated signals.

## Definition of Done
- Trends are clustered and scored.
- Evidence is ranked and exposed.
- The API can serve top trends deterministically.

## Handoff notes for implementation agents
Keep the first scoring model simple and explainable. Optimize for trust and repeatability over sophistication.
