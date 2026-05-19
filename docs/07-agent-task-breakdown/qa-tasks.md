# QA Tasks

```yaml
task_id: Q-001
title: Validate source crawl and report happy path
role: Reviewer
phase: 05-reporting
module: module-reporting
context: Ensure the pipeline can produce a daily recommendation from a saved source crawl.
goal: Verify the end-to-end MVP slice works on fixture or test data.
inputs:
  - crawler output
  - processed items
  - scored trends
  - report output
outputs:
  - validation notes
files:
  - tests/*
steps:
  - run source crawl smoke path
  - verify dedupe and scoring
  - verify report body includes evidence
acceptance_criteria:
  - the pipeline produces a valid top-3 recommendation report
tests:
  - integration tests
  - fixture regression tests
dependencies:
  - phases 01 through 05
doc: treat this as the MVP truth test.
```
