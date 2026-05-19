# Decision Log

## D-001
- Decision: FastAPI backend for API layer.
- Rationale: lightweight, typed, and fast to scaffold.

## D-002
- Decision: PostgreSQL as system of record.
- Rationale: durable relational storage for crawl, trend, and report data.

## D-003
- Decision: Redis for queue/cache.
- Rationale: supports jobs and lightweight coordination.

## D-004
- Decision: Markdown first for reporting.
- Rationale: quickest useful daily artifact.

## D-005
- Decision: raw HTML snapshots on local filesystem first.
- Rationale: debugging and reproducibility.
