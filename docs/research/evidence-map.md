# Research evidence map

The supplied `LOOSY-DOCUMENTATION-RESEARCH.zip` contains 16 Markdown research documents and 15 Mermaid diagrams. They were reviewed and used as evidence while preparing this documentation. Their raw drafts are not republished wholesale; this curated site preserves technical findings, relevant diagrams, source references and uncertainties in topic pages.

## Research coverage

| Research topics | Curated destination | Implementation evidence |
|---|---|---|
| Project overview, specification, inventory, documentation audit | [Project Intelligence](../project-intelligence.md), [Feature inventory](../project/feature-inventory.md) | `PROJECT_INTELLIGENCE.md`; `backend/app/main.py`; `backend/app/webui/` |
| System, frontend/backend, data flow | [Architecture](../architecture/system.md), [Frontend](../architecture/frontend.md), [Data flow](../architecture/data-flow.md) | `backend/app/main.py`; `backend/app/api/`; `backend/app/webui/` |
| AI agent, intent, planning, error recovery | [Agent orchestration](../intelligence/orchestration.md), [Intent](../intelligence/intent.md), [Execution](../intelligence/execution.md) | `backend/app/agents/`; `backend/app/core/llm.py` |
| Voice pipeline and authentication | [Voice architecture](../voice/architecture.md), [Voice authentication](../voice/authentication.md) | `backend/app/api/voice_pipeline.py`; `backend/app/services/` |
| Tools, browser, desktop, filesystem, approvals | [Tool gateway](../automation/tool-gateway.md), [Browser](../automation/browser.md), [Approval](../automation/approval.md) | `backend/app/tools/gateway.py`; `backend/app/tools/`; `backend/app/core/request_effect.py` |
| Memory, database, RAG | [Memory](../memory/architecture.md), [Database](../memory/database.md), [RAG](../memory/rag.md) | `backend/app/services/local_embeddings.py`; model and memory modules |
| Security, APIs, stack, tests, roadmap, visuals | [Security](../security/architecture.md), [API reference](../api/endpoints.md), [Testing](../engineering/testing.md), [Roadmap](../project/roadmap.md), [Gallery](../gallery/index.md) | Audit references are listed in the respective pages and `PROJECT_INTELLIGENCE.md` |

## Curated Mermaid sources

All 15 Mermaid diagram topics are retained as curated editable sources, with six topic diagrams rewritten to make evidence and status limits explicit. The first nine are: [system architecture](../diagrams/mermaid/01_system_architecture.mmd), [frontend/backend](../diagrams/mermaid/02_frontend_backend.mmd), [agent lifecycle](../diagrams/mermaid/03_agent_lifecycle.mmd), [voice pipeline](../diagrams/mermaid/04_voice_pipeline.mmd), [tool approval](../diagrams/mermaid/05_tool_approval.mmd), [browser automation](../diagrams/mermaid/06_browser_automation.mmd), [memory architecture](../diagrams/mermaid/07_memory_architecture.mmd), [database entities](../diagrams/mermaid/08_database_entities.mmd), and [security boundaries](../diagrams/mermaid/09_security_boundaries.mmd).

The diagram library includes desktop automation, API request flow, feature dependencies, error recovery, full request lifecycle and roadmap in addition to the first nine. The editable set is curated for clarity and source correspondence; it is not a raw archive copy. Source-level descriptions do not imply runtime validation; see [status definitions](../project/status.md) and [known security limitations](../security/known-vulnerabilities.md).
