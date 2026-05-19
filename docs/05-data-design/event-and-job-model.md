# Event and Job Model

## Event types
- crawl_started
- crawl_succeeded
- crawl_failed
- parse_succeeded
- parse_failed
- process_succeeded
- process_failed
- score_succeeded
- score_failed
- report_generated
- report_delivered

## Job types
- crawl_source
- test_crawl_source
- process_items
- score_trends
- generate_report
- send_report

## Common job fields
- job_id
- job_type
- source_id
- run_id
- status
- attempt
- started_at
- finished_at
- error_message

## Notes
- Jobs and events should be linked to source and run identifiers.
- Every failure should be persisted with enough context to retry or diagnose it.
