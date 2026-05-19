# Risk Register

## R1 Source layout drift
- Impact: parser failures
- Mitigation: fixture-based parser tests and source-specific templates

## R2 Unsafe crawling scope
- Impact: compliance and legal risk
- Mitigation: compliance metadata, robots/ToS review, rate limits

## R3 Overbuilt data model
- Impact: slower delivery
- Mitigation: phase-gated schema additions

## R4 Noisy scoring
- Impact: poor recommendations
- Mitigation: deterministic scoring, evidence ranking, calibration

## R5 Silent delivery failure
- Impact: report not reaching team
- Mitigation: delivery status persistence and visible failure records

## R6 Missing source health visibility
- Impact: broken pipelines go unnoticed
- Mitigation: add per-source health and crawl diagnostics in API/dashboard
