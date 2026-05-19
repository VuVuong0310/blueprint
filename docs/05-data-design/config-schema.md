# Config Schema

## Files
### configs/sources.yaml
- sources list
- url
- parser key
- schedule
- compliance metadata

### configs/niches.yaml
- niche id
- niche name
- keywords
- priority

### configs/competitors.yaml
- competitor id
- homepage/blog/changelog urls
- watch rules
- rate limits

### configs/reports.yaml
- report schedule
- markdown options
- delivery targets

## Common fields
- id
- name
- enabled
- description
- owner role
- compliance flags

## Validation rules
- required URLs must be valid
- compliance fields cannot be empty for active sources
- schedules must be parseable
