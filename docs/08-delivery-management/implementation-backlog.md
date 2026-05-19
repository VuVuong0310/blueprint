# Implementation Backlog

## Backlog ordering rules
- Highest priority items unblock the next phase.
- Slices come before broader phase work when they reduce risk.
- Keep each item small enough to become a single implementation ticket.

```yaml
id: BL-001
title: Create repo skeleton and baseline local stack
phase: 00-foundation
slice: slice-01-foundation-healthcheck
module: module-api
owner_role: Backend Architect
priority: P0
complexity: M
dependencies: []
description: Establish the canonical repo layout, Docker Compose stack, shared settings/logger modules, PostgreSQL and Redis connectivity, and a FastAPI health endpoint.
acceptance_criteria:
  - repository folders match the agreed structure
  - GET /health returns ok
  - Postgres and Redis start via Docker Compose
  - shared settings and logger modules load cleanly
test_requirements:
  - health endpoint test
  - settings unit test
  - compose startup smoke test
suggested_agent_prompt: "Implement the foundation slice only. Create the repo skeleton, Docker Compose stack, shared settings/logger, FastAPI health endpoint, PostgreSQL and Redis connections, and Alembic bootstrap without adding business logic."
```

```yaml
id: BL-002
title: Bootstrap Alembic migration skeleton
phase: 00-foundation
slice: slice-01-foundation-healthcheck
module: module-api
owner_role: Backend Architect
priority: P0
complexity: M
dependencies:
  - BL-001
description: Set up Alembic conventions and initial migration scaffolding so later schema work can evolve safely.
acceptance_criteria:
  - Alembic can initialize and run locally
  - initial migration structure exists
  - migration commands are documented for the team
test_requirements:
  - migration dry-run
  - startup verification after migration setup
suggested_agent_prompt: "Add Alembic scaffolding to the foundation slice. Do not define production tables yet; only establish the migration structure and conventions."
```

```yaml
id: BL-003
title: Define source registry and compliance contract
phase: 01-crawler-core
slice: slice-02-first-source-hackernews
module: module-source-registry
owner_role: Crawler Engineer
priority: P0
complexity: M
dependencies:
  - BL-001
description: Define the source metadata structure, parser key mapping, schedule fields, and compliance checklist needed to safely crawl public sources.
acceptance_criteria:
  - sources can be represented with URL, type, parser key, schedule, and compliance metadata
  - compliance validation rejects incomplete or unsafe source definitions
test_requirements:
  - config schema validation test
  - compliance validation test
suggested_agent_prompt: "Implement the source registry contract for Content Trend OS. Keep it YAML-driven and compliance-aware, with no crawling logic yet."
```

```yaml
id: BL-004
title: Implement Scrapling fetcher wrapper and raw snapshot hooks
phase: 01-crawler-core
slice: slice-02-first-source-hackernews
module: module-crawler-core
owner_role: Crawler Engineer
priority: P0
complexity: M
dependencies:
  - BL-003
description: Wrap page fetching behind a reusable crawler interface and add raw HTML snapshot capture hooks for debugging and traceability.
acceptance_criteria:
  - wrapper can fetch a public page and return response metadata
  - raw snapshot reference is produced for each crawl attempt
  - rate-limit and robots/ToS assumptions are represented in the contract
test_requirements:
  - mocked fetch unit test
  - snapshot write/read test
suggested_agent_prompt: "Build the crawler fetch wrapper and raw snapshot hook only. Keep fetch, parse, and persistence separate, and respect public-source compliance boundaries."
```

```yaml
id: BL-005
title: Add parser template system for first source
phase: 01-crawler-core
slice: slice-02-first-source-hackernews
module: module-parser-layer
owner_role: Crawler Engineer
priority: P0
complexity: M
dependencies:
  - BL-004
description: Create source-specific parser templates so Hacker News can be parsed deterministically from saved HTML.
acceptance_criteria:
  - parser can extract structured fields from a fixture HTML snapshot
  - parser behavior is source-specific and testable
  - parser failures are visible
test_requirements:
  - fixture-based parser test
suggested_agent_prompt: "Implement source-specific parser templates for the first crawl source. Do not add generic ML extraction or scoring."
```

```yaml
id: BL-006
title: Implement first-source test crawl command
phase: 01-crawler-core
slice: slice-02-first-source-hackernews
module: module-worker
owner_role: Backend Architect
priority: P0
complexity: M
dependencies:
  - BL-004
  - BL-005
description: Add a test crawl command that runs a single source end to end and outputs parsed results for verification.
acceptance_criteria:
  - command executes a crawl for Hacker News
  - parsed output is produced or persisted
  - failures are easy to diagnose
test_requirements:
  - command smoke test
  - integration test if feasible
suggested_agent_prompt: "Add a one-source test crawl command that exercises the fetcher and parser together. Keep it focused on verification, not scheduling or scoring."
```

```yaml
id: BL-007
title: Persist crawl runs, raw pages, and content items
phase: 02-data-storage
slice: slice-03-store-content-items
module: module-raw-storage
owner_role: Backend Architect
priority: P0
complexity: M
dependencies:
  - BL-004
  - BL-005
description: Store crawl runs, raw pages, and parsed content items in PostgreSQL with filesystem snapshot references for raw HTML.
acceptance_criteria:
  - crawl runs are persisted
  - raw page records reference snapshot paths
  - content items retain source provenance and content hashes
test_requirements:
  - persistence integration test
  - snapshot path round-trip test
suggested_agent_prompt: "Implement the first storage slice. Persist crawl runs, raw pages, and content items while keeping raw HTML on the filesystem and metadata in Postgres."
```

```yaml
id: BL-008
title: Build canonical normalization and dedupe pipeline
phase: 03-processing-pipeline
slice: slice-04-basic-processing
module: module-processing
owner_role: Data Pipeline Engineer
priority: P0
complexity: M
dependencies:
  - BL-007
description: Normalize URL, text, date, and language fields; generate content hashes; and deduplicate stored items deterministically.
acceptance_criteria:
  - normalization produces canonical fields
  - duplicates collapse by deterministic rules
  - processed items are reproducible from fixtures
test_requirements:
  - normalization unit tests
  - dedupe regression tests
suggested_agent_prompt: "Implement deterministic normalization and dedupe for stored content items. Use fixtures and keep rules explainable."
```

```yaml
id: BL-009
title: Add keyword extraction and cluster-ready outputs
phase: 03-processing-pipeline
slice: slice-04-basic-processing
module: module-processing
owner_role: Data Pipeline Engineer
priority: P1
complexity: S
dependencies:
  - BL-008
description: Extract lightweight keywords/features and shape processed items into a cluster-ready format for scoring.
acceptance_criteria:
  - keyword features are generated from normalized text
  - output format is directly consumable by the scoring module
test_requirements:
  - fixture-based keyword test
  - output shape validation test
suggested_agent_prompt: "Add keyword extraction and cluster-ready shaping to the processing pipeline. Keep the logic deterministic and minimal."
```

```yaml
id: BL-010
title: Implement scoring formula and evidence ranking
phase: 04-trend-scoring
slice: slice-05-trend-score
module: module-trend-scoring
owner_role: Data Pipeline Engineer
priority: P0
complexity: M
dependencies:
  - BL-008
  - BL-009
description: Score trend clusters with explainable weights and rank evidence items so the strongest recommendations are visible.
acceptance_criteria:
  - trend clusters receive reproducible scores
  - each trend includes ranked evidence
  - score breakdown is stored or returned
test_requirements:
  - scoring formula tests
  - evidence ranking tests
suggested_agent_prompt: "Implement explainable trend scoring and evidence ranking. Keep the first model simple, transparent, and fixture-tested."
```

```yaml
id: BL-011
title: Expose trends API for ranked recommendations
phase: 04-trend-scoring
slice: slice-05-trend-score
module: module-api
owner_role: Backend Architect
priority: P0
complexity: M
dependencies:
  - BL-010
description: Publish the top scored trends through a read API that includes evidence and score breakdowns.
acceptance_criteria:
  - GET /trends returns ranked trends
  - evidence is included in the response
  - filters and sorting are stable enough for dashboard preview
test_requirements:
  - endpoint contract test
  - response shape validation
suggested_agent_prompt: "Add the trends read API on top of the scoring output. Keep the response evidence-first and read-only."
```

```yaml
id: BL-012
title: Generate Markdown daily report and report preview API
phase: 05-reporting
slice: slice-06-markdown-report
module: module-reporting
owner_role: Reporting Engineer
priority: P0
complexity: M
dependencies:
  - BL-010
  - BL-011
description: Render the top 3 recommendations into a daily Markdown report and expose the latest report through an API preview endpoint.
acceptance_criteria:
  - report answers what to create today and why
  - report includes supporting evidence
  - latest report can be fetched from the API
test_requirements:
  - snapshot rendering test
  - preview API contract test
suggested_agent_prompt: "Implement Markdown report generation and report preview only. Keep it concise, evidence-backed, and reproducible."
```

```yaml
id: BL-013
title: Add Slack delivery adapter for reports
phase: 05-reporting
slice: slice-07-slack-report
module: module-integrations
owner_role: Reporting Engineer
priority: P1
complexity: M
dependencies:
  - BL-012
description: Send the report summary to Slack and persist delivery status without blocking report generation.
acceptance_criteria:
  - Slack webhook receives a readable report summary
  - success or failure is recorded
  - report generation still succeeds if Slack fails
test_requirements:
  - mocked webhook test
  - delivery status persistence test
suggested_agent_prompt: "Add the Slack delivery adapter for report output. Keep delivery asynchronous or failure-tolerant and record the result."
```

```yaml
id: BL-014
title: Build dashboard shell and sources views
phase: 06-admin-dashboard
slice: slice-08-admin-source-ui
module: module-admin-dashboard
owner_role: Frontend Engineer
priority: P1
complexity: M
dependencies:
  - BL-001
  - BL-007
description: Create the admin dashboard shell and source list/detail views so operators can inspect source health and compliance.
acceptance_criteria:
  - dashboard shell renders consistently
  - sources list and detail views display API data
  - compliance status is visible
test_requirements:
  - page render tests
  - component tests
suggested_agent_prompt: "Build the dashboard shell and source views only. Keep the UI simple and table-first, using real API data."
```

```yaml
id: BL-015
title: Add report preview UI
phase: 06-admin-dashboard
slice: slice-09-report-preview-ui
module: module-admin-dashboard
owner_role: Frontend Engineer
priority: P1
complexity: M
dependencies:
  - BL-012
  - BL-014
description: Let operators preview the latest Markdown report and inspect evidence-linked recommendations inside the dashboard.
acceptance_criteria:
  - latest report renders in the UI
  - top recommendations and evidence are visible
  - report data matches API output
test_requirements:
  - page integration test
  - preview rendering test
suggested_agent_prompt: "Add the report preview screen in the dashboard. Keep it read-only, evidence-driven, and lightweight."
```

```yaml
id: BL-016
title: Create content queue MVP
phase: 08-content-queue
slice: slice-10-content-queue-mvp
module: module-content-queue
owner_role: Backend Architect
priority: P1
complexity: M
dependencies:
  - BL-010
  - BL-012
description: Generate queue records from the top trend recommendations so content teams have a visible production backlog.
acceptance_criteria:
  - top recommendations become queue items
  - queue items retain evidence and report linkage
  - basic status can be viewed or updated
test_requirements:
  - queue generation test
  - queue persistence test
suggested_agent_prompt: "Implement the minimal content queue workflow. Convert top recommendations into queue records with traceable evidence and simple statuses."
```

```yaml
id: BL-017
title: Add source compliance and operational observability guardrails
phase: 10-hardening-observability
slice: slice-01-foundation-healthcheck
module: module-observability
owner_role: Backend Architect
priority: P2
complexity: M
dependencies:
  - BL-003
  - BL-006
  - BL-007
  - BL-012
description: Standardize logging, add failure visibility, and ensure compliance metadata and source health are visible across the system.
acceptance_criteria:
  - logs include source and run correlation fields
  - crawl and processing failures are diagnosable
  - compliance metadata is surfaced for operators
test_requirements:
  - logging format test
  - observability hook test
  - compliance validation test
suggested_agent_prompt: "Add observability and compliance guardrails across the platform. Keep the implementation minimal but sufficient for daily operations."
```
```
