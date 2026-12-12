# Complete Codebase Inventory

## Repository structure

| Area | Relative path | Responsibility |
|---|---|---|
| Backend root | `backend/` | FastAPI service, packaging, migrations, tests, launchers |
| API routers | `backend/app/api/` | HTTP/WebSocket endpoints |
| Agent graph | `backend/app/agents/` | LangGraph orchestration, classifier/planner/executors/synthesis |
| Core | `backend/app/core/` | configuration, database, LLM/Ollama, security, routing, metrics |
| Models | `backend/app/models/` | SQLAlchemy entities |
| Services | `backend/app/services/` | memory/RAG, voice, automation, backup, operations, schedulers |
| Tools | `backend/app/tools/` | gateway, registry, browser, desktop, files, documents, development |
| Voice | `backend/app/voice/` | capture, VAD, wake word, STT, TTS, authentication, diagnostics |
| Desktop | `backend/app/desktop/` | application registry, UI Automation, shortcuts/context |
| Security | `backend/app/security/` | approvals, redaction, credentials, filesystem/browser/desktop boundaries |
| Integrations | `backend/app/integrations/` | providers and platform clients/services |
| Web UI | `backend/app/webui/` | V3 3D robot interface and API bridges |
| Tests | `backend/tests/` | 33 pytest modules |
| Migrations | `backend/alembic/` | SQLAlchemy/Alembic database migrations |
| Packaging | `backend/LOOSY.spec`, `installer/`, `release/`, `scripts/` | Windows desktop packaging/release tooling |

## Quantified inventory

- 411 Python files in `backend/app/`
- 33 pytest modules in `backend/tests/`
- 141 FastAPI route/WebSocket decorators in `backend/app/api/`

## Frontend structure

| Module | Path | Purpose | Inputs | Outputs | Dependencies | Status |
|---|---|---|---|---|---|---|
| V3 page | `backend/app/webui/index.html` | Primary self-hosted UI shell | Browser DOM/events | Rendered assistant workspace | CSS, JS, WebGL | Implemented |
| UI controller | `backend/app/webui/app.js` | Scene, approval, task, chat bindings | DOM events, bridge callbacks | UI state updates | agentState, agentBridge | Implemented |
| Agent bridge | `backend/app/webui/agent-bridge.js` | Frontend API communication | User requests/session/task IDs | SSE/REST responses | `/api/v1/chat`, tasks, approvals | Implemented |
| Backend bridge | `backend/app/webui/loosy-backend-bridge.js` | Backend bridge adapter | API payloads | UI state | REST API | Implemented |
| UI state | `backend/app/webui/agent-state.js` | Canonical visual/agent state | Agent events | Animation state/finish/motion | app.js | Implemented |
| 3D scene | `backend/app/webui/robot-scene.js` | WebGL robot rendering | agentState runtime | Canvas visualization | Browser WebGL | Implemented |
| Styles | `backend/app/webui/styles.css` | Responsive UI styling | HTML classes/theme | CSS rendering | index.html | Implemented |

## Backend entry points

| Module | Path | Purpose | Inputs | Outputs | Dependencies | Status |
|---|---|---|---|---|---|---|
| Root launcher | `backend/main.py` | Delegates to FastAPI app and launches Uvicorn | Environment/startup args | Running API | `app.main:app` | Implemented |
| FastAPI app | `backend/app/main.py` | Middleware, lifespan, router registration, static UI | HTTP, environment | API/UI responses | settings/database/plugins/schedulers | Implemented |
| Chat CLI | `backend/run_agent.py` | Unified terminal assistant | stdin/text | Agent response | agent graph | Implemented |
| Voice CLI | `backend/run_voice_agent.py` | Standalone voice runner | microphone | speech/text response | voice pipeline | Implemented |

## Core services and agents

| Module | Path | Purpose | Inputs | Outputs | Dependencies | Status |
|---|---|---|---|---|---|---|
| Agent graph | `backend/app/agents/graph.py` | LangGraph state machine | Human message/state | Final response/tool effects | LangGraph/classifier/executors | Implemented |
| Intent classifier | `backend/app/agents/classifier.py` | Deterministic and model-assisted routing | transcript, state | `next_node`, intent/effect/domain | request effect, Ollama | Implemented |
| Planner | `backend/app/agents/planner.py` | Creates/validates plan DAG | goal/query/effect | plan/structured plan | Ollama | Implemented |
| Security agent | `backend/app/agents/security.py` | Policy and authorization gate | plan/request state | approval/denial | ToolGateway/security modules | Implemented |
| Universal executor | `backend/app/agents/universal_tool_controller.py` | Executes bound plan tools | structured step/result state | ToolResult | ToolRegistry/Gateway | Implemented |
| Synthesizer | `backend/app/agents/synthesizer.py` | Builds final text response | plan/tool/results/context | text + voice content | Ollama optional | Implemented |
| Memory agent | `backend/app/agents/memory.py` | Stores relevant agent context | state | memory updates | MemoryService | Implemented |
| Error recovery | `backend/app/agents/error_recovery.py` | Retry/recovery routing | error/retry state | revised state | graph router | Partial |
| Research agent | `backend/app/agents/research.py` | Web/wikipedia research | plan step/query | research notes | web search/Wikipedia | Implemented |
| Coding agent | `backend/app/agents/coding.py` | Code-related response/tool handling | query/code state | generated content/result | LLM/tool environment | Partial |

## Database, voice, automation

| Module | Path | Purpose | Inputs | Outputs | Dependencies | Status |
|---|---|---|---|---|---|---|
| SQLAlchemy DB | `backend/app/core/database.py` | Engine/session/init | settings.database_url | DB sessions | SQLite default | Implemented |
| Memory/RAG | `backend/app/services/memory.py`, `backend/app/services/rag.py` | Local Chroma vector retrieval and SQL memory | text/query/files | ranked context | ChromaDB, SQLAlchemy | Implemented |
| Voice pipeline | `backend/app/voice/pipeline.py` | Noise/VAD/STT/wake/emotion/agent/TTS orchestration | PCM/WAV/transcript | text/audio/latencies | Faster-Whisper, pyttsx3, Ollama | Implemented |
| Voice auth | `backend/app/voice/master_voice.py` | Speaker embedding/template verification | audio/owner template | auth score/state | ONNX/NumPy/DPA PI | Implemented |
| Browser automation | `backend/app/services/browser_automation.py` | Playwright browser control | URLs/actions | page/tool results | Playwright | Implemented |
| Desktop automation | `backend/app/desktop/`, `backend/app/tools/desktop_tools.py` | Supported app/window/control operations | app/action/params | tool result | Win32/UIA/pyautogui | Windows-dependent |
| Background automation | `backend/app/services/background_automation_service.py` | schedules/watchdog/events | automation definitions | history/execution | APS-like scheduler/thread/filesystem/watchdog | Implemented |
| Tool gateway | `backend/app/tools/gateway.py` | validate/risk/approval/fingerprint | tool/action params | assessment/result | registry/security/models | Implemented |
