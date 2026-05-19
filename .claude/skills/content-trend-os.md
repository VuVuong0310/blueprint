# Skill: Content Trend OS Development

Use this skill when working on Content Trend OS.

Core mental model:

Raw public signals are not the product.
The product is:

Signal
→ evidence
→ trend cluster
→ content decision
→ production queue
→ feedback loop

Pipeline layers:

1. Source configuration
2. Crawling
3. Raw storage
4. Parsing
5. Normalization
6. Deduplication
7. Keyword extraction
8. Clustering
9. Trend scoring
10. Insight generation
11. Report rendering
12. Content queue
13. Feedback loop

Default scoring formula:

Trend Score =
  25% velocity
+ 20% source diversity
+ 20% engagement proxy
+ 15% novelty
+ 10% competitor relevance
+ 10% business relevance

MVP priority:
Build a real daily report before building a beautiful dashboard.

First vertical slice:
Hacker News
→ content_items
→ trends
→ Markdown report

When uncertain:
- choose boring, inspectable architecture
- keep configs explicit
- add observability
- make source failures visible
