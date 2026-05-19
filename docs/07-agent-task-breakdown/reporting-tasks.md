# Reporting Tasks

```yaml
task_id: R-001
title: Implement Markdown daily report renderer
role: Reporting Engineer
phase: 05-reporting
module: module-reporting
context: The MVP needs a daily answer in Markdown before the dashboard is valuable.
goal: Generate a concise evidence-backed report with the top 3 content pieces.
inputs:
  - scored trends
  - evidence list
outputs:
  - markdown report body
  - report artifact metadata
files:
  - packages/reporting/*
  - docs/06-api-contracts/reports-api.md
steps:
  - define report sections
  - render top 3 items
  - include evidence bullets
acceptance_criteria:
  - report answers what to create today and why
  - report can be reproduced from stored inputs
tests:
  - markdown snapshot test
dependencies:
  - trend scoring slice
doc: keep the report short and evidence-grounded.
```
