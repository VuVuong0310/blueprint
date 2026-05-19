# Entity Relationships

## Core flow
sources -> crawl_runs -> raw_pages -> content_items -> processed_items -> trend_clusters -> trend_items -> reports -> content_queue_items

## Relationships
- A source can have many crawl runs.
- A crawl run can produce many raw pages.
- A raw page can produce many content items.
- A content item can produce one normalized processed record.
- A trend cluster can include many trend items.
- A report can create many queue items.

## Notes
- Raw pages and content items must preserve source provenance.
- Trend clusters should not exist without supporting items.
- Queue items should always trace back to a trend cluster and report.
