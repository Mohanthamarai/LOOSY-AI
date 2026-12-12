# Documentation Audit

## Verification status

- Source paths and module responsibilities are evidence-backed.
- API routes are extracted from FastAPI decorators.
- Architecture diagrams are derived from actual graph, routers, DB, and voice code.
- Test suite result is evidence-backed.
- Live provider/model/hardware behavior is not claimed.
- The source worktree was modified before and during this audit; no source files were changed by the audit.

## Quantified inventory

- 411 Python source files under `backend/app/`.
- 33 pytest modules under `backend/tests/`.
- 141 HTTP/WebSocket route decorators found in `backend/app/api/`.

## Missing information

- Exact test count due `-q` output/snapshot configuration.
- Live Ollama model availability and generation latency.
- Live STT model availability.
- Microphone/speaker device compatibility.
- Live browser/desktop behavior.
- Live OAuth credentials and provider connectivity.
- Production deployment secret configuration.
- PostgreSQL or Redis runtime.
- Verified UI screenshots.

## Audit findings

### Implemented

- FastAPI app and static WebUI.
- LangGraph agent graph.
- Ollama-only LLM factory.
- SQLite SQLAlchemy models.
- ChromaDB RAG/memory.
- Voice pipeline and diagnostics.
- Tool registry/gateway/approval.
- Browser/desktop/filesystem/development automation.
- Tests and packaging.

### Partially implemented

- Coding agent depth.
- Voice wake/auth hardware readiness.
- Third-party integrations.
- Messaging providers.
- Error recovery.

### Planned or unverified

- Real multi-user authentication.
- Cloud model routing.
- PostgreSQL/Redis production architecture.
- Remote deployment.
- Live provider verification.
