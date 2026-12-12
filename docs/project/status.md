# Implementation status

## Status definitions

- **Implemented:** an execution path is present in the audited source.
- **Partial:** capability exists, with optional components, platform constraints, or incomplete verification.
- **Experimental:** a candidate path has limited validation.
- **Planned:** identified as future work in the research snapshot.
- **Not verified:** current evidence does not establish behavior.

## Current snapshot

The source shows a FastAPI service and Web UI, local Ollama path, LangGraph agent graph, SQL persistence, Chroma memory/RAG, voice routes, tool registry/gateway, approval service, browser/desktop/filesystem capabilities, provider integrations and packaging/tests.

Runtime readiness varies. Voice, desktop and integrations are partial; multi-user authentication and remote deployment are not established. The README’s feature matrix and [Feature inventory](feature-inventory.md) give per-capability details.

## Version ambiguity

The application interface label is V.03; this documentation showcase is version 2.0.0. They are separate labels, and no release mapping is verified. In the audited backend snapshot, `app/core/version.py` and `pyproject.toml` report 1.0.2; the source intelligence report also records a 2.0.0 health/version label. Reconcile these artifacts before treating any number as a release guarantee.

## Evidence

Claims are tied to the source paths in `PROJECT_INTELLIGENCE.md` and the supplied 16-document research set. Historical application test outcomes are not documentation build outcomes.
