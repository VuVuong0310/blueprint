# Frontend Tasks

```yaml
task_id: UI-001
title: Build dashboard shell and navigation
role: Frontend Engineer
phase: 06-admin-dashboard
module: module-admin-dashboard
context: The admin dashboard needs a stable shell before any specific views are added.
goal: Create the basic layout and navigation structure.
inputs:
  - API overview
  - dashboard module spec
outputs:
  - dashboard shell
files:
  - apps/admin-dashboard/*
steps:
  - scaffold app shell
  - add navigation
  - add shared layout
acceptance_criteria:
  - pages render with a consistent shell
  - navigation is visible and usable
tests:
  - layout render test
dependencies:
  - API contracts
notes: Do not add complex charts before data is available.
```
