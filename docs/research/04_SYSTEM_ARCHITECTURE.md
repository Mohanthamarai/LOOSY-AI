# System Architecture

## Frontend architecture

The frontend is a static HTML/CSS/JavaScript WebUI mounted from `backend/app/webui/` at `/ui`. It uses a 3D canvas scene and an application-state singleton. API communication is implemented through `agent-bridge.js`, `loosy-backend-bridge.js`, and REST/SSE/WebSocket endpoints.

Key assets:

- `backend/app/webui/index.html`
- `backend/app/webui/app.js`
- `backend/app/webui/agent-bridge.js`
- `backend/app/webui/loosy-backend-bridge.js`
- `backend/app/webui/agent-state.js`
- `backend/app/webui/robot-scene.js`

## Backend architecture

FastAPI is instantiated in `backend/app/main.py`, installs security/CORS/rate-limit middleware, starts schedulers, reconciles tasks, registers 27 API routers, and mounts `/ui`.

## API communication

- HTTP REST under `/api/v1`, with provider routes also mounted as `/api/providers`.
- SSE streaming from chat endpoints.
- WebSocket for `/api/v1/voice/ws/stream`.
- Static UI mounted at `/ui`.
- Browser UI bridges call chat, task, voice, approval, and operation APIs.

## AI model integration

`backend/app/core/llm.py` and `backend/app/core/ollama_provider.py` provide an Ollama-only chat model. Default model is `llama3.1:8b`. Legacy Flash/Pro factory names resolve to the same configured model.

## Agent orchestration

`backend/app/agents/graph.py` defines a LangGraph state machine:

`classifier → conversation/planner/clarification/reasoning/executors/knowledge/research/security`

Plan execution transitions through security, ToolGateway, executor nodes, error recovery, and synthesis. Agent state includes messages, plan, result, memory, security, task, retry, and tool fields.

## Memory architecture

- SQLAlchemy SQL database stores users, sessions, messages, memories, tasks, approvals, reminders, events, automations, notifications, and audit records.
- ChromaDB persistent collections store knowledge, conversation memory, user facts, and session document context.
- `LocalHashEmbeddingFunction` supplies local hash vectors; the system does not use an external embedding API.

## Voice pipeline

Noise suppression → VAD → optional wake-word audio check → STT → text wake-word check → emotion → voice skills → agent graph → TTS streaming.

## Browser and desktop automation

- Browser: Playwright plus domain policy, URL policy, request guards, confirmation, screenshot/page/text/table actions.
- Desktop: Windows app registry/UIA/shortcuts/pyautogui/pyperclip, with approved application and operation boundaries.

## Security boundaries

- Loopback application middleware and startup guard.
- Security headers and UI-specific CSP.
- Tool risk classification and approval.
- Filesystem real-path validation.
- Browser domain and URL policy.
- Desktop allowed-app and power-delay policy.
- Input sanitization and secret-like memory rejection.

## External services

No cloud LLM provider is active. Optional live integrations include Gmail, Google/ Microsoft calendars, Outlook, Slack, Teams, Telegram, Discord, WhatsApp, GitHub, GitLab, Jira, Notion, Trello, Spotify, YouTube, and social platforms; implementation status varies and live connectivity is not assumed.
