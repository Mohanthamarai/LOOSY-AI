# Memory and Database Architecture

## SQL database

- Engine: SQLAlchemy 2.
- Default: SQLite.
- Configurable URL: `DATABASE_URL`.
- Default database path is normalized under the LOOSY user-data directory.
- No evidence of active PostgreSQL runtime in the audited source.

## SQL entities

| Entity | Table | Relationships |
|---|---|---|
| User | `users` | sessions, memories, audit logs |
| Session | `sessions` | user, messages |
| Message | `messages` | session |
| Memory | `memories` | user |
| AuditLog | `audit_logs` | user |
| ToolApproval | `tool_approvals` | user |
| Task | `tasks` | session, user, active approval |
| Reminder | `reminders` | user |
| CalendarEvent | `calendar_events` | user |
| ScheduledAction | `scheduled_actions` | user |
| BackgroundAutomation | `background_automations` | user/history |
| Notification | `notifications` | user |
| IntegrationApproval | `integration_approvals` | user |

## Relationships

`User 1→N Session 1→N Message`; `User 1→N Memory`; `User 1→N Task/Reminder/CalendarEvent/Notification/Automation/Approval/AuditLog`. Tasks reference a session and optional active ToolApproval.

## ChromaDB

Three memory/RAG areas use persistent local Chroma:

- `conversation_memory_phase8_v1`
- `user_facts_phase8_v1`
- `loosy_knowledge_phase8_v1`

Session document context uses a separate collection name derived from session ID. Embeddings are provided locally by `LocalHashEmbeddingFunction`; no external embedding API is used.

## Conversation memory

Chat messages persist in SQL. Memory retrieval combines:

1. Chroma vector query filtered by user.
2. SQL fallback over recent memories.
3. Lexical score and distance ranking.
4. Character/context limits.

## Persistent memory

`MemoryService.storeMemory` validates content length and secret-like patterns, writes SQL first, then upserts Chroma. Deletion removes SQL and attempts vector deletion.

## RAG

Uploads are restricted to PDF, TXT, MD, CSV, JSON, Python, HTML, CSS, JS, and TS. Files are chunked, size/chunk limited, and indexed in Chroma with user/source/document metadata. Retrieval filters user, similarity threshold, and context character limits.

## Retention and security

- No TTL-based SQL cleanup was verified.
- Tool approvals store pending parameters only and scrub/replace terminal data in the approval service.
- Memory refuses apparent API key/token/password/private key content.
- Chroma and SQLite are local persistent directories under user data.
- RAG document content is marked untrusted context.
