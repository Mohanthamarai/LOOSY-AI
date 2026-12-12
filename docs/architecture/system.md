# System architecture

## Purpose

Describe the source-backed components and their request boundaries. The diagram summarizes inspected code paths; optional integrations and device-bound features may not be enabled in a given environment.

## Overview

The FastAPI process mounts API router groups and serves the browser UI. Chat and voice routes pass input into classification and agent/task services. The agent path can use the configured Ollama model, memory retrieval and registered capabilities. ToolRegistry dispatch is mediated by ToolGateway and approval services. Tools then call local application services, persistence or optional providers. Responses return through the API and UI.

```mermaid
flowchart LR
  U[User: text/audio] --> UI[HTML / CSS / JavaScript UI]
  UI --> API[FastAPI routers]
  API --> ROUTE[Chat / voice / task routing]
  ROUTE --> AG[Classifier and LangGraph agents]
  AG <--> LLM[Local Ollama integration]
  AG <--> MEM[SQL memory and Chroma RAG]
  AG --> REG[Tool registry]
  REG --> GW[ToolGateway: policy and approval]
  GW -->|permitted| SVC[Tool services]
  GW -->|decision needed| HITL[Approval service and UI/API]
  HITL -->|revalidate| SVC
  SVC --> LOCAL[Browser / desktop / filesystem]
  SVC --> DB[(SQLite / SQLAlchemy)]
  SVC --> EXT[Optional provider APIs]
  AG --> SYN[Response synthesis]
  SYN --> API
```

## Components and files

- **Frontend:** `backend/app/webui/index.html`, `app.js`, bridge modules and `robot-scene.js`.
- **HTTP/API:** `backend/app/main.py` and router modules under `backend/app/api/`.
- **Reasoning:** `backend/app/agents/` plus `backend/app/core/request_effect.py` and `core/llm.py`.
- **Execution boundary:** `backend/app/tools/registry.py`, `gateway.py` and `backend/app/security/`.
- **Storage:** `backend/app/core/database.py`, `backend/app/models/`, and `backend/app/services/memory.py` / `rag.py`.

## Execution flow

1. A client submits a chat, task or voice request to an API route.
2. The route validates input and calls the associated service or agent path.
3. The active path classifies the request and may create a plan, retrieve context or request clarification.
4. For tool work, a registered capability is evaluated and sent through the gateway.
5. The gateway applies policy and approval rules before execution; downstream results are returned to the agent/API.
6. Responses and task state are persisted or emitted according to endpoint behavior.

## Dependencies and limits

The documented path depends on Python backend dependencies and, by feature, Ollama, ChromaDB, audio packages/models, Playwright/browser, Windows desktop libraries and provider credentials. This local-first architecture is not proof of a hardened remote deployment. See [security architecture](../security/architecture.md).
