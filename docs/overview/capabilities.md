# Capabilities

## Purpose

This page summarizes capability areas visible in the audited source and states the practical limits attached to each.

| Capability | Status | Source evidence | Runtime dependency or limitation |
|---|---|---|---|
| Chat sessions, messages and streaming | Implemented in source | `backend/app/api/chat.py` | Requires service and configured local model |
| Local LLM path | Implemented in source | `backend/app/core/llm.py`, `ollama_provider.py` | Ollama and selected model must be available |
| Intent classification and planning | Implemented in source | `backend/app/agents/classifier.py`, `planner.py`, `backend/app/core/request_effect.py` | Plans may use model output and deterministic fallback |
| LangGraph workflow | Implemented in source | `backend/app/agents/graph.py` | Not all legacy agents participate in every request |
| Voice processing | Partial | `backend/app/api/voice_pipeline.py`, `backend/app/voice/` | Optional packages, model files, audio device and platform |
| Voice identity | Partial | `backend/app/voice/master_voice.py`, `speaker_verification.py` | Hardware and security performance not validated |
| Browser automation | Implemented in source | `backend/app/services/browser_automation.py` | Playwright/browser installation, policy and web challenges |
| Desktop control | Partial | `backend/app/services/desktop_control.py`, `backend/app/desktop/` | Windows-specific adapters and app allowlist |
| Filesystem tools | Implemented with constraints | `backend/app/tools/file_tools.py`, `backend/app/security/filesystem.py` | Policy-scoped file operations |
| Memory and RAG | Implemented in source | `backend/app/services/memory.py`, `rag.py` | Chroma local hash embeddings; no semantic benchmark claimed |
| Integrations | Partial | `backend/app/integrations/` | Provider-specific credentials, OAuth and connectivity |
| Multi-user remote service | Planned / not verified | Research and source audit | JWT verification bypass and local-only boundary remain |

## Inputs and outputs

The API accepts text and audio-related requests. Depending on route, the system returns structured chat/task data, streamed text/events, audio transcription results or tool status. Exact examples are in the [API reference](../api/endpoints.md).

## Evidence limitations

Source files show implementation paths, not deployment uptime, model quality, biometric accuracy or third-party availability. Historical test results are summarized separately in [Testing](../engineering/testing.md).
