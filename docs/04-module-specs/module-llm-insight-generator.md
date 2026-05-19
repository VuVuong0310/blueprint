# Module LLM Insight Generator

## Purpose
Generate concise narrative insights from scored trends for human decision support.

## Responsibilities
- summarize trend evidence
- suggest content angles
- produce human-readable insight text
- keep output grounded in evidence

## Non-responsibilities
- primary scoring source
- unsupported claims generation
- autonomous publishing

## Interfaces
- scored trend inputs
- report generator
- content queue generator

## Inputs
- trend clusters
- evidence list
- score breakdowns

## Outputs
- insight summaries
- suggested content angles
- confidence notes

## Data model
- trend id
- summary
- angle suggestions
- evidence references

## Config
- prompt templates
- output length limits
- safety rules

## Main workflows
- summarize a trend cluster
- extract content recommendations
- generate report-ready prose

## Error handling
- hallucination risk
- empty evidence sets
- prompt failure

## Observability
- prompt version
- output length
- evidence coverage

## Security/compliance considerations
- must cite evidence
- avoid private or sensitive data

## Test strategy
- snapshot tests for prompt/output formatting
- evidence-grounding tests

## MVP version
Optional insight layer after deterministic scoring exists.

## Production version
Tighter prompt control and feedback-aware summarization.

## Open questions
- when to introduce this module relative to report generation
