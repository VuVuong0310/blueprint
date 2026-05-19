# Database Schema

## Tables
### sources
- id
- name
- url
- source_type
- parser_key
- active
- schedule
- compliance fields
- created_at
- updated_at

### crawl_runs
- id
- source_id
- job_type
- status
- started_at
- finished_at
- error_message
- created_at

### raw_pages
- id
- source_id
- crawl_run_id
- url
- snapshot_path
- content_hash
- fetched_at
- http_status
- created_at

### content_items
- id
- source_id
- crawl_run_id
- raw_page_id
- canonical_url
- title
- summary
- published_at
- language
- content_hash
- created_at

### processed_items
- id
- content_item_id
- normalized_url
- normalized_text
- normalized_date
- dedupe_key
- keywords_json
- created_at

### trend_clusters
- id
- cluster_key
- title
- score
- score_breakdown_json
- evidence_count
- created_at

### trend_items
- id
- trend_cluster_id
- content_item_id
- evidence_rank
- evidence_type
- created_at

### reports
- id
- report_date
- markdown_path
- preview_json
- delivery_status
- created_at

### content_queue_items
- id
- trend_cluster_id
- report_id
- title
- status
- priority
- evidence_json
- created_at

### integrations
- id
- name
- type
- config_json
- active
- created_at

### job_events
- id
- run_id
- job_type
- status
- payload_json
- created_at

## Important columns
- content_hash for dedupe
- snapshot_path for debugging
- score_breakdown_json for explainability
- evidence_json for traceability

## Relationships
- sources 1:N crawl_runs
- crawl_runs 1:N raw_pages
- raw_pages 1:N content_items
- content_items 1:1 or 1:N processed_items
- trend_clusters 1:N trend_items
- trend_clusters 1:N content_queue_items
- reports 1:N content_queue_items

## Index suggestions
- sources(url)
- crawl_runs(source_id, started_at)
- raw_pages(content_hash)
- content_items(content_hash)
- processed_items(dedupe_key)
- trend_clusters(score DESC)
- content_queue_items(status, priority)

## Data lifecycle
- raw artifacts retained longer than derived records when possible
- reports and trend data kept for reproducibility
- queue items retained until closed or archived

## Raw snapshot storage strategy
- store raw HTML on filesystem first
- DB stores snapshot path and checksum only
- path should be deterministic by source and run

## Retention considerations
- raw pages may later be pruned with explicit policy
- processed and scored records should keep enough history for audit and reports
