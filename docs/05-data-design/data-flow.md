# Data Flow

## Flow
1. Source registry provides crawl targets.
2. Worker fetches public source pages.
3. Raw HTML snapshots are stored.
4. Parser extracts content items.
5. Processing normalizes and deduplicates items.
6. Clustering groups related items.
7. Scoring ranks clusters.
8. Reporting renders Markdown output.
9. API and dashboard preview the latest report.
10. Queue items are created from top recommendations.

## Notes
- Each step should be independently observable.
- Each output should preserve source provenance.
- The raw artifact should be the debugging source of truth.
