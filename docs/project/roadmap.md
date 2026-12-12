# Roadmap

Items below are future work from the supplied research, not shipped capabilities.

## Release hardening

- Restore JWT signature verification and remove fixed-user defaults.
- Add explicit multi-user authentication and authorization tests.
- Reconcile the app/package version mismatch and establish clean release artifacts.

## Test stabilization

- Produce an exact test inventory.
- Add voice, browser and desktop integration fixtures with isolation.
- Expand approval replay, traversal, credential-redaction and API contract tests.

## Security and privacy

- Define protected secret storage and key rotation.
- Improve voice enrollment isolation, backup encryption and support-bundle redaction.
- Define audit-event retention and export behavior.

## Voice and agent reliability

- Standardize wake-word backends and validate device selection.
- Add audio quality/latency benchmarks and clear runtime status.
- Expand plan/result verification and bounded retry telemetry.

## Integrations and deployment

- Classify each provider using live verification.
- Establish SQLite versus PostgreSQL deployment scope and justify Redis if retained.
- Validate signed installer/update and any container deployment before making release claims.

Research coverage and source relationships are summarized in the [curated evidence map](../research/evidence-map.md).
