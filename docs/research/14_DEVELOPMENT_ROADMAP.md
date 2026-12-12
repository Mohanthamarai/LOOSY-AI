# Development Roadmap

## Milestone 1 — Release hardening

- Restore real JWT verification and remove fixed-user defaults.
- Add explicit multi-user authentication/authorization tests.
- Generate and document environment setup for production.
- Reconcile the FastAPI/pyproject version mismatch.
- Establish clean release artifacts and remove stale candidate/build outputs from source tracking.

## Milestone 2 — Test stabilization

- Add exact test inventory/report generation.
- Install or mock faster-whisper for voice tests.
- Add browser automation integration fixtures.
- Add desktop automation test isolation.
- Add security tests for JWT, local-only boundaries, approval replay, traversal, and credential redaction.
- Add API contract tests for every endpoint group.

## Milestone 3 — Security and privacy

- Implement persistent secret storage and key rotation.
- Add per-user voice enrollment isolation.
- Add support-bundle redaction guarantees and backup encryption.
- Add audit-log export and security event retention policy.
- Remove legacy credential/key fields where not needed.

## Milestone 4 — Voice readiness

- Standardize wake-word backend across Windows/other platforms.
- Validate WASAPI/PyAudio device selection.
- Add automated audio quality and latency benchmarks.
- Implement graceful STT/TTS provider status reporting.
- Improve microphone permission/error UX.

## Milestone 5 — Agent reliability

- Add plan verification and repair tests for ambiguous goals.
- Make result verification explicit for all tool categories.
- Improve bounded retry/replan telemetry.
- Continue convergence to Ollama-local model routing.
- Document deterministic vs model-assisted behavior.

## Milestone 6 — Integrations

- Move provider setup behind explicit live verification.
- Add integration health and reconnect state.
- Complete OAuth test coverage.
- Classify each provider as implemented/partial/planned.

## Milestone 7 — Deployment

- Decide SQLite-only local mode versus PostgreSQL mode.
- Use Redis only if justified and tested.
- Add signed installer/update process.
- Add container production validation.
- Publish OpenAPI artifact and frontend screenshots.
