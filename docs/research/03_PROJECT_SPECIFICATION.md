# Complete Project Specification

## Functional requirements

### Implemented

- Create, list, and retrieve chat sessions/messages.
- Stream chat responses and send normal chat completions.
- Process audio transcripts and audio clips.
- Transcribe using faster-whisper with provider fallback behavior.
- Detect wake words and voice activity.
- Verify enrolled owner voice using a master voice implementation.
- Invoke Ollama for local chat/planning/reasoning/synthesis.
- Build plans and execute bound tools through LangGraph.
- Maintain persistent SQL tasks and approval records.
- Store memories in SQLite plus local ChromaDB.
- Upload documents and retrieve RAG context.
- Search web/Wikipedia sources.
- Control supported browser and desktop operations.
- Read/write/list/search/copy/move/delete selected filesystem locations.
- Create/edit document formats and run selected development commands.
- Manage reminders, calendar events, notifications, background automations, and operations.
- Provide system, model, voice, and diagnostics endpoints.
- Provide backups and support-bundle export.

### Partially implemented

- Live third-party integrations: clients/services exist for many providers, but each service may require external credentials and live validation.
- Gmail/Google/Microsoft integration: OAuth and local credential mechanisms exist; live status is environment-dependent.
- Voice wake-word: textual and audio implementations exist, but hardware accuracy is device-dependent.
- Coding agent: code-oriented routing and development tools exist, while repair/verifier depth varies.
- Browser actions: robust service exists, but browser/MFA/CAPTCHA handling is policy-dependent.

### Planned or unverified

- Multi-user production authentication: currently dependency is a default bypass user.
- PostgreSQL: SQLAlchemy supports a configurable URL, but active default and migrations are SQLite-oriented.
- Redis: listed dependency/config value but no established active runtime role was verified.
- Cloud model routing: legacy compatibility names only; active Ollama-only implementation.
- Public remote deployment: blocked by local-only middleware and loopback startup guard.

## Non-functional requirements

- Local-first processing for LLM and vector memory.
- Loopback/local-client boundary.
- Security headers and CSP.
- Human confirmation for higher-risk actions.
- Tool parameter sanitization and approval fingerprints.
- Audit/logging and operational reconciliation.
- Rate limiting.
- Config validation at startup.
- Graceful fallback where optional voice/automation dependencies are unavailable.
- Windows desktop support, including WASAPI, Windows voice/TTS, UIA, and tray/runtime components.

## Product capabilities

- 3D responsive Web UI with state visualization.
- Text and streaming chat.
- Wake-word/voice pipeline.
- Agent graph and tool gateway.
- Task lifecycle and operation center.
- Persistent memory and RAG.
- Local model management.
- Approvals and sensitive-action controls.
- Browser, desktop, file, document, development, and notification automation.
- Backup and diagnostics.

## Current limitations

- JWT signature verification is bypassed in `get_current_user`.
- Default development user is seeded and used by all normal dependencies.
- The active system is single-machine/local-user oriented.
- Optional voice dependencies and hardware APIs can degrade features.
- Chroma fallback is SQL-based for memory; RAG has no fake context fallback.
- Local hash embeddings are not semantic neural embeddings.
- Existing large untracked packaging/build outputs indicate an evolving repository and dirty worktree.
- Test evidence was partially running at the time of extraction; final status must be recorded after completion.
