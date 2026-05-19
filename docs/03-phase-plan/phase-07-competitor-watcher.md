# Phase 07 Competitor Watcher

## Objective
Add structured monitoring for competitor homepages, blogs, and changelogs to enrich trend signals.

## Why this phase matters
Competitor movement is a high-value signal for content strategy and trend prioritization.

## Scope
- competitor source registry support
- homepage/blog/changelog monitoring
- change detection hooks
- comparison-friendly evidence records

## Out of scope
- Full competitive intelligence suite
- Heavy visual diff tooling
- Deep account-based monitoring

## Sub-phases
1. Competitor registry expansion
2. Change capture
3. Change-to-trend linkage
4. Health reporting

## Deliverables
- Competitor sources monitored on schedule
- Change events captured as evidence
- Trend enrichment from competitor movement

## Required modules
- module-competitor-watcher
- module-crawler-core
- module-source-registry
- module-processing

## Dependencies
- Phase 01 Crawler Core
- Phase 02 Data Storage
- Phase 03 Processing Pipeline

## Step-by-step execution plan
1. Extend source registry for competitor definitions.
2. Capture homepage/blog/changelog changes.
3. Normalize changes into comparable evidence.
4. Link changes to trend clusters.
5. Surface source health and change freshness.

## Engineering tasks
### F7-T01
- Task ID: F7-T01
- Title: Extend registry for competitor sources
- Owner role: Crawler Engineer
- Description: Add competitor-specific source fields and metadata.
- Inputs: competitor list requirements
- Outputs: competitor registry contract
- Files likely touched: configs/competitors.yaml, docs/05-data-design/*
- Acceptance criteria: competitor entries can be defined and validated
- Test requirements: schema test
- Dependencies: Phase 01
- Estimated complexity: S

### F7-T02
- Task ID: F7-T02
- Title: Implement competitor change capture
- Owner role: Crawler Engineer
- Description: Detect and store meaningful page changes for competitor sources.
- Inputs: competitor registry and fetcher wrapper
- Outputs: change events
- Files likely touched: packages/competitor_watcher/*
- Acceptance criteria: changed content is captured consistently
- Test requirements: fixture-based diff tests
- Dependencies: F7-T01
- Estimated complexity: M

### F7-T03
- Task ID: F7-T03
- Title: Link competitor changes to trend evidence
- Owner role: Data Pipeline Engineer
- Description: Attach competitor changes as evidence inputs to trend clusters.
- Inputs: change events
- Outputs: enriched evidence records
- Files likely touched: packages/trend_scoring/*
- Acceptance criteria: competitor changes can appear in trend evidence
- Test requirements: evidence selection tests
- Dependencies: F7-T02
- Estimated complexity: M

## Risks
- Change noise from cosmetic page updates.
- Overweighting competitor signals relative to public demand signals.
- Registry drift across competitor definitions.

## Definition of Done
- Competitor sources are monitored.
- Changes are captured and linked to evidence.
- Competitor signals improve recommendation quality.

## Handoff notes for implementation agents
Focus on meaningful changes, not full visual diffs. The goal is strategic evidence, not page archiving.
