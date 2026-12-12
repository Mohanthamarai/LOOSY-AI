# Project intelligence

> **Role:** Audited reference for this documentation set. **Scope:** the LOOSY application source snapshot in `D:\OLLAMA\lOOSY_NEW`, primarily `backend/`. The separate `D:\LOOSY\AI-LOOSY` path named in the original planning prompt was unavailable. This repository contains documentation only; no application source is published here.

## Evidence rules

Claims combine the workspace audit `LOOSY_PROJECT_INTELLIGENCE.md`, the supplied research archive, and spot checks of source modules named below. The archive reports a completed `python -m pytest -q` run with two voice integration skips; that is historical evidence, not a test run for this documentation repository. Live hardware, provider and model behavior is not inferred from code presence.

**Implemented** means source paths show an execution path; it does not imply a verified deployment. **Partial** means code exists but a material path is optional, environment-specific or incomplete. **Experimental** means a candidate behavior has limited verification. **Planned** means research identifies future work. **Not verified** means evidence is insufficient.

## Stack and active paths

| Concern | Source-backed implementation | Main references |
|---|---|---|
| API and UI | FastAPI app mounts router groups under `/api/v1` and serves a browser UI | `backend/app/main.py`, `backend/app/webui/` |
| Agent workflow | LangGraph `StateGraph`; classifier/effect routing and planner modules | `backend/app/agents/graph.py`, `classifier.py`, `planner.py`, `backend/app/core/request_effect.py` |
| Model path | LLM factory resolves to configured local Ollama implementation; legacy provider/tier compatibility is not active cloud routing | `backend/app/core/llm.py`, `ollama_provider.py`, `config.py` |
| Persistence | SQLAlchemy relational store, default SQLite in audited configuration; ChromaDB for local memory/RAG | `backend/app/core/database.py`, `backend/app/models/`, `backend/app/services/memory.py`, `rag.py` |
| Embeddings | `LocalHashEmbeddingFunction`; not evidence of a neural embedding model | `backend/app/services/local_embeddings.py` |
| Voice | faster-whisper STT, wake-word alternatives, VAD and local TTS paths; optional dependencies/devices affect operation | `backend/app/api/voice_pipeline.py`, `backend/app/voice/`, `backend/app/services/tts.py` |
| Tool execution | Registry dispatch is mediated by ToolGateway; policy and action approvals are implemented | `backend/app/tools/registry.py`, `gateway.py`, `backend/app/security/approvals.py` |
| Browser / desktop | Playwright browser service and Windows-oriented desktop controls with policy modules | `backend/app/services/browser_automation.py`, `desktop_control.py`, `backend/app/security/browser.py`, `desktop.py` |
| Integrations | Provider adapters exist; live use depends on credentials, OAuth and external services | `backend/app/integrations/`, `backend/app/api/integrations.py` |

## Feature status summary

| Feature | Status | Evidence / qualification |
|---|---|---|
| FastAPI service, routers and Web UI | Implemented in source | Router mounting in `main.py`; runtime deployment not tested here |
| Local Ollama chat path | Implemented in source | `core/llm.py`, `core/ollama_provider.py`; model must be available locally |
| Agent graph, classification and planning | Implemented in source | `agents/graph.py`, `classifier.py`, `planner.py`; legacy modules may not be active |
| Task lifecycle and tool approvals | Implemented in source | `services/task_orchestrator.py`, `tools/gateway.py`, `security/approvals.py` |
| Voice pipeline | Partial | API and modules exist; UI microphone control in audited snapshot is preview behavior |
| Voice authentication | Partial | Enrollment/verification paths exist; device, model and anti-spoof readiness not established |
| Browser automation | Implemented with runtime caveats | Playwright, browser availability and policy constrain operations |
| Desktop automation | Partial | Windows platform and app allowlist constrain coverage |
| Filesystem tools | Implemented with policy boundary | `tools/file_tools.py`, `security/filesystem.py`; not an unrestricted shell |
| Memory and document retrieval | Implemented in source | SQL + Chroma; local hash embeddings limit semantic claims |
| Calendar/reminders and background automation | Implemented / partial | Scheduling configuration and fresh approvals affect behavior |
| External integrations | Partial | Provider-specific setup and live credentials required |
| Remote or multi-user deployment | Planned / not verified | Local-only request boundary is active; production authentication is not established |

## API surface

`backend/app/main.py` mounts chat, knowledge, personal, voice, TTS, desktop, integrations, voice-pipeline, system, intent, metrics, approvals, tasks, calendar/reminders, development, messaging, automations, notifications, browser, events, setup, models, operations, diagnostics and backup routers. Most use `/api/v1`; the provider router is mounted separately. Examples are in [API reference](docs/api/endpoints.md). Details reflect the audited source snapshot.

## Security findings and limitations

- The local-client boundary and loopback startup guard describe the intended single-machine boundary, not a hardened multi-user service.
- The source audit records JWT signature verification as bypassed in the current-user path and a seeded default developer identity. Do not claim API JWT authentication is enforced based only on a dependency.
- A tool approval service and policy modules exist; their presence is not a security audit or proof that every route is gated.
- Voice enrollment/authentication does not establish biometric accuracy, liveness detection or production readiness.
- Credentials, `.env`, databases, voiceprints, audio, logs and support bundles are sensitive and must not be copied into public documentation.

## Test evidence and unknowns

The supplied research reports pytest completion with two skipped voice integration tests because STT was unavailable, plus dependency deprecation warnings. The exact test count was not verified. This documentation build does not claim live Ollama generation, microphone/speaker tests, live browser/desktop actions, OAuth calls, a security review or a completed secret scan. See [Testing](docs/engineering/testing.md) and [Known issues](docs/project/known-issues.md).

## Version and repository caveats

The application version is described as 2.0.0 in app metadata/health reporting, while `backend/pyproject.toml` carries 1.0.2 in the audited snapshot. The source repository was evolving and already dirty during inspection; status claims are tied to that snapshot, not a reproducible release commit. This documentation showcase intentionally omits application code.
