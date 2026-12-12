# Visual Documentation Specifications

## 1. High-level architecture

- Purpose: show UI/API/agents/tools/storage/external boundaries.
- Components: WebUI, FastAPI, LangGraph, Ollama, SQLite, ChromaDB, voice, browser, desktop, integrations.
- Direction: Browser → API; API → graph; graph → Ollama/tools; tools → OS/providers; context → memory stores.
- Mermaid: `mermaid/01_high_level_architecture.mmd`.

## 2. Frontend/backend

- Static WebUI mounted under `/ui`; API `/api/v1`; SSE, WebSocket, REST.
- Mermaid: `mermaid/02_frontend_backend.mmd`.

## 3. Agent architecture

- Classifier routes to conversation, planner, clarification, reasoning, or direct executors.
- Planner → security → executor(s) → synthesis → memory.
- Mermaid: `mermaid/03_agent_architecture.mmd`.

## 4. Voice pipeline

- Capture → noise → VAD → optional wake-word → STT → emotion/skills → agent graph → TTS.
- Mermaid: `mermaid/04_voice_pipeline.mmd`.

## 5. User request lifecycle

- REST/SSE or voice → sanitize/session → fast-path or graph → approval/task/memory → response.
- Mermaid: `mermaid/05_request_lifecycle.mmd`.

## 6. Tool execution

- Bound step → registry lookup → validation/risk/policy → confirmation or execution → result verification.
- Mermaid: `mermaid/06_tool_execution.mmd`.

## 7. Browser automation

- API/tool → browser policy → Playwright session → page action/data extraction → verification.
- Mermaid: `mermaid/07_browser_automation.mmd`.

## 8. Desktop automation

- API/tool → desktop allowed-app/power policy → UIA/registry/pyautogui → verification.
- Mermaid: `mermaid/08_desktop_automation.mmd`.

## 9. Memory architecture

- Chat/session SQL + memory SQL; Chroma vector collections; lexical fallback.
- Mermaid: `mermaid/09_memory_architecture.mmd`.

## 10. Database relationships

- Mermaid ER: `mermaid/10_database_relationships.mmd`.

## 11. Security boundaries

- Loopback boundary; JWT bypass state; local-user default; tool gateway; approvals; browser/desktop/filesystem policies.
- Mermaid: `mermaid/11_security_boundaries.mmd`.

## 12. API request lifecycle

- Client → middleware → dependency → router/service → DB/provider → response.
- Mermaid: `mermaid/12_api_request_lifecycle.mmd`.

## 13. Feature dependency map

- Mermaid: `mermaid/13_feature_dependencies.mmd`.

## 14. Error recovery

- Executor failure → retry/error state; side-effect failure terminal; policy hold terminal; hard cap → synthesis.
- Mermaid: `mermaid/14_error_recovery.mmd`.

## 15. Roadmap

- Mermaid: `mermaid/15_roadmap.mmd`.

## Existing visual assets

- Primary UI: `backend/app/webui/index.html`
- 3D scene: `backend/app/webui/robot-scene.js`
- UI screenshot capture is not present as a verified application asset.
- Existing project presentations/PDFs outside backend:
  - `LOOSY_FULL_SYSTEM_DOCUMENTATION.pdf`
  - `LOOSY_FULL_SYSTEM_PRESENTATION.pptx`
  - `LOOSY_Stronger_Intelligent_Ideas.pptx`
- No source screenshots were inventoried under `screenshots-inventory/` until validated captures are created.
