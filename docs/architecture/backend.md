# Backend architecture

## Purpose

Map the Python service layers and the active request boundary.

## Application layers

1. **Application entry:** `backend/app/main.py` creates FastAPI, configures middleware, serves the UI and mounts routers.
2. **API routers:** `backend/app/api/` groups chat, voice, tasks, tools, integrations, browser, memory/knowledge, operations and related routes.
3. **Core services:** `backend/app/core/` contains configuration, database setup, provider factory and cross-cutting routing/security utilities.
4. **Agents and orchestration:** `backend/app/agents/` includes graph, classifier, planner, controllers and response synthesis.
5. **Capabilities:** `backend/app/tools/` defines registry and gateway boundaries; `backend/app/services/` implements browser, desktop, memory, RAG and other services.
6. **Persistence:** SQLAlchemy models and migration support provide structured state; ChromaDB stores vector-indexed content.

## Request path

```mermaid
flowchart TD
  ASGI[Uvicorn / ASGI] --> APP[FastAPI app]
  APP --> MW[Local boundary, headers, limits, logging]
  MW --> ROUTER[Versioned API router]
  ROUTER --> SERVICE[Domain service or agent graph]
  SERVICE --> MODEL[Ollama / local models]
  SERVICE --> CAP[Registered tool capability]
  CAP --> GATE[ToolGateway and approval]
  GATE --> INTEG[Local operation or provider adapter]
  SERVICE --> STORE[(SQLAlchemy and ChromaDB)]
  SERVICE --> OUT[HTTP / streaming response]
```

## Configuration and dependencies

The backend uses settings from `backend/app/core/config.py` and package metadata in `backend/pyproject.toml` plus dependency files. The inspected application is Windows-oriented for desktop and audio surfaces. Ollama, browser installation, audio models/devices and provider credentials are separate runtime prerequisites.

## Security note

A local-only boundary is present, but JWT verification bypass and seeded developer identity are recorded in the audit. Do not expose this backend as a multi-user network service based on middleware alone.
