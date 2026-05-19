# Module Execution Index

## Module dependency graph
- `module-api` depends on foundation and data contracts.
- `module-worker` depends on foundation.
- `module-crawler-core` depends on `module-source-registry`, `module-parser-layer`, and `module-raw-storage`.
- `module-source-registry` depends on config schema and compliance rules.
- `module-parser-layer` depends on crawler core and source registry.
- `module-raw-storage` depends on foundation storage config.
- `module-processing` depends on storage and raw content item shape.
- `module-trend-scoring` depends on processing outputs.
- `module-llm-insight-generator` depends on scoring outputs.
- `module-reporting` depends on scoring and optional LLM insights.
- `module-admin-dashboard` depends on API contracts and report outputs.
- `module-competitor-watcher` depends on crawler core and storage.
- `module-content-queue` depends on reporting and scoring.
- `module-integrations` depends on reporting.
- `module-auth-roles` depends on dashboard and API access assumptions.
- `module-observability` depends on every runtime module.
- `module-compliance` depends on source registry.

## Parallel-safe modules
- Documentation-only modules can run in parallel.
- `module-observability` can often be drafted in parallel with phase planning.
- `module-auth-roles` can be drafted in parallel with non-mutating modules.
- `module-integrations` can be planned in parallel with reporting, but implementation should wait for report contracts.

## Requires completed APIs or data schema
- `module-api`
- `module-reporting`
- `module-content-queue`
- `module-trend-scoring`
- `module-admin-dashboard`

## Prompts to run
- `11-module-prompts/module-api.md`
- `11-module-prompts/module-worker.md`
- `11-module-prompts/module-crawler-core.md`
- `11-module-prompts/module-source-registry.md`
- `11-module-prompts/module-parser-layer.md`
- `11-module-prompts/module-raw-storage.md`
- `11-module-prompts/module-processing.md`
- `11-module-prompts/module-trend-scoring.md`
- `11-module-prompts/module-llm-insight-generator.md`
- `11-module-prompts/module-reporting.md`
- `11-module-prompts/module-admin-dashboard.md`
- `11-module-prompts/module-competitor-watcher.md`
- `11-module-prompts/module-content-queue.md`
- `11-module-prompts/module-integrations.md`
- `11-module-prompts/module-auth-roles.md`
- `11-module-prompts/module-observability.md`
- `11-module-prompts/module-compliance.md`
