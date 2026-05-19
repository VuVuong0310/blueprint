# Crawler Tasks

```yaml
task_id: C-001
title: Create source registry schema for initial sources
role: Crawler Engineer
phase: 01-crawler-core
module: module-source-registry
context: The crawler needs a validated source registry before any source can be crawled reliably.
goal: Define the metadata contract for initial public sources and competitors.
inputs:
  - MVP source list
  - compliance requirements
outputs:
  - validated source registry schema
files:
  - configs/sources.yaml
  - configs/competitors.yaml
  - docs/05-data-design/config-schema.md
steps:
  - define required fields
  - add compliance metadata fields
  - add validation notes
acceptance_criteria:
  - every active source can describe url, parser key, schedule, and compliance data
  - unsafe source definitions are rejected
tests:
  - schema validation tests
  - config fixture tests
dependencies:
  - phase 00 foundation
notes: Keep this registry YAML-driven for MVP.
```
