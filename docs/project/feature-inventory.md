# Feature inventory

| Feature | Status | Evidence paths | Dependency / limitation |
|---|---|---|---|
| Chat sessions/messages/streaming | Implemented in source | `backend/app/api/chat.py` | Ollama for model response |
| Model management | Implemented in source | `backend/app/api/models.py`, `core/local_model_manager.py` | Local Ollama service |
| Agent planning/task tracking | Implemented in source | `agents/graph.py`, `planner.py`, `services/task_orchestrator.py` | Plan quality not benchmarked |
| Voice processing | Partial | `api/voice_pipeline.py`, `voice/`, `services/tts.py` | Optional packages/models/devices; UI mic preview |
| Voice authentication | Partial | `voice/master_voice.py`, `speaker_verification.py`, `api/voice_auth.py` | Hardware/anti-spoof readiness unverified |
| Tool approval gateway | Implemented in source | `tools/gateway.py`, `security/approvals.py` | Not a substitute for API auth |
| Browser automation | Implemented with caveats | `services/browser_automation.py`, `api/browser.py` | Playwright/browser and site policy |
| Desktop control | Partial | `services/desktop_control.py`, `desktop/` | Windows and allowlist dependent |
| Filesystem tools | Implemented with constraints | `tools/file_tools.py`, `security/filesystem.py` | Scoped paths/policy |
| Conversation memory | Implemented in source | `services/memory.py`, `models/memory.py` | SQL + Chroma; local hash embeddings |
| Knowledge RAG | Implemented in source | `services/rag.py`, `api/knowledge.py` | Parser support and Chroma; quality unbenchmarked |
| Calendar/reminders | Implemented in source | `api/calendar_reminders.py`, scheduler services | Runtime scheduling/configuration |
| Background automation | Partial | `services/background_automation_service.py`, `api/automations.py` | Configuration and reapproval for consequential actions |
| Provider integrations | Partial | `integrations/`, `api/integrations.py` | Credentials and live connectivity |
| Diagnostics and backup | Implemented in source | diagnostics/backup API and services | Runtime behavior not independently exercised here |
| Remote multi-user authentication | Planned / not verified | Current-user dependency and security audit | JWT verification bypass remains documented |
| PostgreSQL/Redis production architecture | Not verified | Configuration/dependency references | Active runtime role not established |

Use [Project Intelligence](../project-intelligence.md) for status definitions and security caveats.

