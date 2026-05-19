# Dependency Map

## Foundation dependencies
- all later phases depend on repo skeleton, env config, and compose stack

## Pipeline dependencies
- crawler core depends on foundation
- storage depends on crawler core
- processing depends on storage
- scoring depends on processing
- reporting depends on scoring
- dashboard depends on reporting and API contracts

## Supporting dependencies
- integrations depend on reporting
- competitor watcher depends on crawler core and storage
- hardening depends on every prior phase
