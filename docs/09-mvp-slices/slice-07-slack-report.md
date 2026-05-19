# Slice 07 Slack Report

## Goal
Deliver the daily recommendation summary to Slack.

## Scope
- webhook sender
- report summary formatting
- delivery status capture

## Acceptance criteria
- Slack webhook receives a report message
- success or failure is recorded

## Dependencies
- markdown report slice

## Implementation notes
- keep payload short and readable
- do not block report generation on Slack delivery
