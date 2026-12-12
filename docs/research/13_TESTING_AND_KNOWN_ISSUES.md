# Testing and Known Issues

## Test execution

- Command: `python -m pytest -q`
- Location: `backend/`
- Result: suite completed successfully.
- Skips: 2 tests in `tests/test_stage2b_voice_integration.py` (STT not available).
- Warnings: deprecation warnings for pyppdf Cryptography/Starlette/FastAPI and Chroma `LocalHashEmbeddingFunction.__init__`.
- An exact collected-test count was not emitted by the local `-q` configuration and collection-only tail; no count is fabricated.

## Test modules

33 test modules cover agent graph, cognitive routing, conversation, integrations, model manager, architecture, voice security, events API, operations, release hardening, providers/messaging, orchestrator, phases 12A–12H, end-to-end behavior, planner robustness, rate limits, voice/STT, tool registry, universal effects, and browser/filesystem stages.

## Known issues and gaps

1. JWT verification bypass is active in `get_current_user`.
2. Default developer user is seeded and used universally.
3. STT integration tests are skipped because STT unavailable in test environment.
4. Local hash embeddings emit a future-compatibility warning.
5. Two FastAPI/Starlette dependency warnings and one pypdf ARC4 cryptography warning require dependency review.
6. Live third-party integration status is environment/credential-dependent.
7. Voice wake/STT/TTS quality depends on optional native packages, hardware, and model availability.
8. Browser automation may encounter CAPTCHA/MFA and is not fully unattended.
9. PostgreSQL/Redis production deployment is not established.
10. Repository worktree has many modified/untracked packaging/build artifacts; do not assume a clean release checkout.

## Testing not claimed

- No live Ollama generation was run in this audit.
- No microphone/speaker hardware test was run.
- No live browser/desktop automation was run.
- No live OAuth/provider APIs were run.
- No secret scan or external penetration test was run.
