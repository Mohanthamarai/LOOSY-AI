# Feature Inventory

| Feature | Problem solved | Internal behavior | Source | Services | Inputs/outputs | Status | Known limitations |
|---|---|---|---|---|---|---|---|
| Text chat | Unified assistant conversation | Session store + graph + memory | `app/api/chat.py`, `app/agents/graph.py` | Ollama, SQLite | message/session → response/SSE | Implemented | Default user and JWT bypass |
| Streaming chat | Perceptible real-time replies | SSE events through chat stream | `app/api/chat.py` | Ollama | message → event stream | Implemented | Client reconnection semantics limited |
| Agent intent routing | Classify chat vs actions | Deterministic plus LLM classifier | `app/agents/classifier.py` | Ollama | text/state → intent/node | Implemented | Ambiguity can remain |
| Planning | Execute multi-step goals | Plan DAG, parameter resolution | `app/agents/planner.py` | Ollama, task service | request → plan | Implemented | Model quality affects plans |
| Human approvals | Prevent unintended side effects | risk assessment/fingerprint/pending record | `app/tools/gateway.py`, `app/security/approvals.py` | SQLite | tool params → approval/result | Implemented | default admin dependency bypasses JWT |
| Tool gateway | Validate and execute tools safely | registry lookup, validation, risk, policy | `app/tools/gateway.py` | security modules | tool/params → ToolResult | Implemented | unimplemented tools fail closed |
| Browser automation | Automate web pages | Playwright with policy guards | `app/services/browser_automation.py` | Playwright | URL/action → page result | Implemented | CAPTCHA/MFA and browser lifecycle constraints |
| Desktop automation | Control supported Windows apps | registry/UIA/pyautogui/shortcuts | `app/tools/desktop_tools.py`, `app/desktop/` | Windows APIs | app/action → result | Windows-implemented | Host/UI permissions vary |
| Filesystem tools | Read/write/manage files safely | real-path and workspace checks | `app/tools/file_tools.py`, `app/security/filesystem.py` | SQLite/config | path/content → result | Implemented | action may be limited to configured roots |
| Document generation | Create Office/text documents | format-specific services/tools | `app/documents/`, `app/tools/document_tools.py` | python-docx/openpyxl/pptx/pypdf | data → file | Implemented | format fidelity depends libraries |
| RAG | Answer from uploaded documents | chunk, hash embed, Chroma query | `app/services/rag.py`, `document_context.py` | ChromaDB | file/query → context | Implemented | local hash embeddings are lexical-ish |
| Long-term memory | Remember user facts/preferences | SQLite source + Chroma collection | `app/services/memory.py` | ChromaDB/SQLite | text/query → ranked memory | Implemented | auto-store disabled by default |
| Voice pipeline | Speakable assistant | noise/VAD/STT/wake/emotion/graph/TTS | `app/voice/pipeline.py` | microphone/STT/TTS/Ollama | audio/text → audio/text | Implemented | optional hardware dependencies |
| Voice authentication | Restrict voice actions | embedding enrollment/verification/challenge | `app/voice/master_voice.py`, `auth.py` | ONNX/NumPy/DPA PI | audio/PIN → auth result | Implemented/partial | model/env-specific |
| Local models | Manage Ollama model lifecycle | Ollama API diagnostics/warm/unload | `app/core/local_model_manager.py` | Ollama | model name → status | Implemented | hardware/Windows-dependent |
| Reminders/calendar | Scheduling and availability | SQL models + scheduler/provider manager | `app/api/calendar_reminders.py` | SQLite | reminder/event → record | Implemented | external providers vary |
| Background automation | Scheduled/watchdog automations | watchdog/scheduler + safe action dispatch | `background_automation_service.py` | SQLite/watchdog | trigger/action → history | Implemented | no distributed scheduling |
| Integrations | Third-party platform operations | per-provider client/config/service/permissions | `app/integrations/` | provider APIs | provider request/result | Partial | credentials/live APIs needed |
| Messaging | Prepare/summarize/send via providers | provider registry and provider adapters | `app/messaging/` | Telegram/Slack/Teams/etc. | conversation/message → result | Partial | live provider setup |
| Development tools | Inspect/edit/test repositories | workspace registry/git/vscode/test services | `app/development/`, `app/tools/dev_tools.py` | Git/VS Code/Python | workspace/command → result | Implemented | command sandbox policy |
| Backup/restore | Preserve/recover data | SHA backup and restore | `app/services/backup_service.py` | filesystem/SQLite | destination/backup → result | Implemented | restore safety depends backup scope |
| Diagnostics | Troubleshoot runtime | component checks/support bundle | `app/services/diagnostics_service.py` | system/Ollama/DB/voice | check request → report | Implemented | support bundle privacy review needed |
