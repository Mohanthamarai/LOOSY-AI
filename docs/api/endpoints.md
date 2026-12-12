# API endpoints

## Purpose

Provide a source-backed route-group index. Exact schemas may change; use generated OpenAPI from the matching application build when available.

## Base paths

Most application routers mount under `/api/v1` in `backend/app/main.py`. The providers router is mounted separately. The audited report also describes root `GET /health`.

| Group | Example routes | Source |
|---|---|---|
| Chat | `POST /api/v1/chat/completions`, `/message`, `/stream`; session routes | `backend/app/api/chat.py` |
| Voice pipeline | `POST /api/v1/voice/pipeline`, `/transcribe`; `GET /diagnostics`; `WS /ws/stream` | `backend/app/api/voice_pipeline.py` |
| Voice wake/listener | `GET/POST /api/v1/voice/wakewords`; listener pause/resume/status | same |
| Tool approvals | Pending approvals; approve/deny by ID | `backend/app/api/tool_approvals.py` |
| Tasks | Active/task status and pause/resume/cancel/retry | task router under `backend/app/api/` |
| Knowledge | Upload and search | `backend/app/api/knowledge.py` |
| Browser | Status/tabs and form inspect/preview | `backend/app/api/browser.py` |
| Desktop | App listing and action request | `backend/app/api/desktop.py` |
| Calendar/reminders | Events and reminders | `backend/app/api/calendar_reminders.py` |
| Integrations | Provider configuration and operations | `backend/app/api/integrations.py`, provider router |
| Operations | Models, diagnostics, backup, notifications and automations | API modules under `backend/app/api/` |

## Request lifecycle

Routes validate data, call a domain service/agent path, and return JSON, stream output or route-specific errors. Listing does not imply every route has identical authentication or approval controls.

## Contract evidence

The supplied audit reports 141 HTTP/WebSocket route decorators in its snapshot; route counts change over time. Consult OpenAPI from a matching application build for exact contracts.
