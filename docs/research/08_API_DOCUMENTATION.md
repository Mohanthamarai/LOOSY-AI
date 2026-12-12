# API Documentation

## API conventions

- FastAPI app: `backend/app/main.py`
- API prefix: `/api/v1` for included chat, knowledge, personal, voice, desktop, integrations, system, metrics, tasks, calendar, development, messaging, automations, notifications, browser, events, setup, models, operations, diagnostics, and backup routers.
- Providers router: `/api/providers`
- Root and UI: `/` and `/health`, `/ui`.
- Standard user dependency is currently a default-user bypass; see `backend/app/core/dependencies.py`.
- Local-only middleware rejects non-loopback clients.
- SlowAPI rate limiter is attached; chat completion/message routes use 60/minute.

## Verified route inventory

| Group | Methods and routes | Source |
|---|---|---|
| Root | `GET /`, `GET /health` | `app/main.py` |
| Chat | `POST /api/v1/chat/sessions`, `GET /api/v1/chat/sessions`, `GET /api/v1/chat/sessions/{session_id}/messages`, `POST /api/v1/chat/sessions/{session_id}/upload`, `POST /api/v1/chat/completions`, `POST /api/v1/chat/message`, `POST /api/v1/chat/stream`, `POST /api/v1/chat/vision` | `app/api/chat.py` |
| Intent | `POST /api/v1/intent` | `app/api/intent.py` |
| Voice | `GET/POST /api/v1/voice/settings`, enroll/verify/PIN/wake/voiceprint routes, pipeline/transcribe/diagnostics/skills/wakewords/challenge/listener routes, WebSocket `/api/v1/voice/ws/stream` | `app/api/voice_auth.py`, `voice_pipeline.py` |
| TTS | `POST /api/v1/tts/speak`, `GET /api/v1/tts/voices`, `POST /api/v1/tts/stream`, `POST /api/v1/tts/stream/sentences` | `tts.py`, `tts_stream.py` |
| Desktop | `POST /api/v1/desktop/action`, `GET /api/v1/desktop/info`, `GET /api/v1/desktop/apps` | `app/api/desktop.py` |
| Browser | `GET /api/v1/browser/status/tabs/page/info`; `POST form/inspect/form/preview` | `app/api/browser.py` |
| Approvals | pending/history/get/deny/approve under `/api/v1/tool-approvals` | `app/api/tool_approvals.py` |
| Tasks | active/history/get/timeline/artifacts/retry/clarify/pause/resume/cancel/list under `/api/v1/tasks` | `app/api/tasks.py` |
| Operations | summary/active/history/voice-status | `app/api/operations.py` |
| Knowledge | upload/search | `app/api/knowledge.py` |
| Personal | greeting/memories/delete/TTS | `app/api/personal.py` |
| Calendar/reminders | CRUD/list and snooze/complete/availability | `app/api/calendar_reminders.py` |
| Automations | create/list/get/update/pause/resume/delete/history | `app/api/automations.py` |
| Notifications | list/read/dismiss/snooze/settings | `app/api/notifications.py` |
| Messaging | providers/status/connect/disconnect/conversations/prepare/summarize | `app/api/messaging.py` |
| Integrations | approve/status/credentials/Google status/disconnect/connect | `app/api/integrations.py` |
| Providers | list/connect/disconnect/check under `/api/providers` | `app/api/providers.py` |
| Models | status/installed/running/select/warm/unload/resources | `app/api/models.py` |
| Development | workspaces and Git status/log/diff/branches | `app/api/development.py` |
| Diagnostics | health/support-bundle/download/repair | `app/api/diagnostics.py` |
| Backup | create/list/download/restore | `app/api/backup.py` |
| Metrics | `/api/v1/metrics/`, `/api/v1/metrics/summary` | `app/api/metrics.py` |
| System | status/metrics | `app/api/system.py` |
| Setup | setup page/check Ollama/complete | `app/api/setup.py` |
| Events | push/stream/assistant/state | `app/api/events.py` |

## Request/response schemas

Pydantic schemas are defined locally in each router: chat, voice, desktop, TTS, messaging, automations, backup, providers, models, tasks, calendar/reminders, notifications, and integrations. Exact fields should be generated from `/docs` at runtime or read from the named router files. No private values are recorded here.

## Authentication and errors

- All normal endpoints using `get_current_user` resolve the seeded default user, not a verified JWT subject.
- Admin endpoints use `get_admin_user`, which checks `is_admin` or owner email.
- 400: invalid request/base64/audio/data.
- 403: non-loopback clients or forbidden admin/action.
- 404: missing session/task/approval/resource.
- 409: expired/replayed approval or state conflict.
- 413: oversized voice payload.
- 500: database/internal failures.
- 502/503: model/provider unavailable behavior varies by endpoint.
