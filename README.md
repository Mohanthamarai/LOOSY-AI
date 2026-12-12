# LOOSY — Intelligence Beyond Conversation

<p align="center"><img src="assets/logo/loosy-wordmark.svg" alt="LOOSY — Perceive. Reason. Remember. Act." width="520" /></p>
<p align="center"><strong>A local-first personal AI assistant built around voice, conversation, memory and controlled automation.</strong></p>
<p align="center"><a href="https://github.com/Mohanthamarai/LOOSY-AI/actions/workflows/documentation.yml"><img alt="Documentation build" src="https://github.com/Mohanthamarai/LOOSY-AI/actions/workflows/documentation.yml/badge.svg"></a> <img alt="Version 2.0.0" src="https://img.shields.io/badge/LOOSY-2.0.0-00E5FF"> <img alt="Documentation showcase" src="https://img.shields.io/badge/repository-documentation-4F8BFF"></p>
<p align="center"><em>Intelligence Beyond Conversation.</em><br>Perceive. Reason. Remember. Act.</p>
<p align="center"><img src="assets/hero/loosy-orb.svg" alt="An original animated blue and cyan LOOSY orb" width="260"></p>

> This repository is a documentation showcase. It does not distribute the LOOSY application source code. Technical descriptions use the source audit and research snapshot linked from [Project Intelligence](PROJECT_INTELLIGENCE.md). Status labels separate code evidence from runtime validation.

## What LOOSY is

LOOSY is a Windows-oriented, local-first personal assistant combining a FastAPI service, browser-based interface, local Ollama model path, persistent application data, voice pipeline and guarded tools. It is designed to accept text or audio, route requests through agent and task components, and use tools for supported local or connected-service actions. Availability depends on installed models, optional packages, device support and provider credentials.

## Explore the documentation

| Area | Start here | Topics |
|---|---|---|
| Product | [Introduction](docs/overview/introduction.md) | Vision, capabilities and current status |
| Architecture | [System architecture](docs/architecture/system.md) | Frontend, backend, request flow and data flow |
| Agent intelligence | [Agent orchestration](docs/intelligence/orchestration.md) | Intent, reasoning, planning, graph execution and recovery |
| Voice | [Voice architecture](docs/voice/architecture.md) | Wake handling, VAD, STT, authentication and TTS |
| Automation | [Tool gateway](docs/automation/tool-gateway.md) | Browser, desktop, filesystem, policy and approval |
| Memory | [Memory architecture](docs/memory/architecture.md) | SQL persistence, ChromaDB and RAG |
| Security | [Security architecture](docs/security/architecture.md) | Local boundary, approvals, authentication gaps and risks |
| API | [API reference](docs/api/endpoints.md) | Route groups, examples, streaming and errors |
| Engineering | [Development setup](docs/engineering/setup.md) | Installation, configuration, testing and troubleshooting |
| Project | [Status and roadmap](docs/project/status.md) | Evidence-based inventory and known limitations |
| Visuals | [Gallery](docs/gallery/index.md) | Original diagrams, animation and screenshot inventory |

The full supplied research set is preserved under [docs/research](docs/research/index.md); the 15 Mermaid diagrams are indexed at [docs/diagrams](docs/diagrams/index.md).

## System at a glance

```mermaid
flowchart LR
  U[User: text or audio] --> UI[Browser UI]
  UI --> API[FastAPI routers]
  API --> AG[Classifier and agent graph]
  AG --> LLM[Configured local Ollama path]
  AG --> MEM[SQL memory and Chroma RAG]
  AG --> REG[Tool registry]
  REG --> GW[Policy and approval gateway]
  GW -->|safe path| TOOL[Supported tool services]
  GW -->|approval required| HITL[Approval decision]
  HITL -->|revalidated| TOOL
  TOOL --> LOCAL[Browser, desktop, files, database]
  TOOL --> EXT[Optional external providers]
  AG --> RESP[Response synthesis]
  RESP --> UI
  UI -->|audio request| VOICE[Voice pipeline]
  VOICE --> AG
  RESP --> TTS[Local TTS path]
```

This diagram is a source-backed summary, not a guarantee that every optional dependency is installed. See [System architecture](docs/architecture/system.md) and the [implementation matrix](docs/project/feature-inventory.md) for evidence and caveats.

## Capability status

| Capability | Evidence status | Important qualification |
|---|---|---|
| FastAPI API and browser UI | Implemented in source | Does not demonstrate a running deployment |
| Ollama-backed chat and planning path | Implemented in source | Model availability and output quality are environment-dependent |
| Agent graph and task orchestration | Implemented in source | Agent modules are not all used for every request |
| Voice capture, wake handling, VAD, STT and TTS | Partial | Optional packages, models and audio hardware affect runtime |
| Voice identity and approval challenge paths | Partial | Hardware, enrollment and anti-spoof performance are not production-validated |
| Browser, desktop and filesystem tools | Implemented / partial by surface | OS, browser availability, policy and app allowlists constrain behavior |
| SQL persistence, memory and document retrieval | Implemented in source | Chroma uses local hash embeddings; semantic quality is not benchmarked |
| Provider integrations | Partial | Credentials, OAuth and live provider behavior vary |
| Multi-user authentication and remote deployment | Planned / not verified | Source audit records a JWT verification bypass and loopback boundary |

Status terms are defined in [Project status](docs/project/status.md). Historical test evidence is separated from checks for this documentation build in [Testing](docs/engineering/testing.md).

## Agent and approval lifecycle

```mermaid
sequenceDiagram
  actor User
  participant API as FastAPI
  participant Agent as Classifier / planner / graph
  participant Gateway as ToolGateway
  participant Approval as Approval service
  participant Tool as Registered tool
  User->>API: Submit request
  API->>Agent: Route chat or command
  Agent->>Gateway: Propose tool name and parameters
  Gateway->>Gateway: Apply policy and risk checks
  alt Approval required
    Gateway->>Approval: Create action-bound approval
    Approval-->>User: Pending decision via API/UI
    User->>Approval: Approve or deny
    Approval->>Gateway: Claim and revalidate approved action
  else Allowed by policy
    Gateway->>Tool: Dispatch permitted operation
  end
  Gateway->>Tool: Execute after applicable checks
  Tool-->>Agent: Tool result or error
  Agent-->>API: Synthesized response
  API-->>User: Response and task state
```

The actual path can vary by endpoint and tool. This represents the documented gateway pattern, not a claim that every route follows an identical approval flow.

## Voice path

```mermaid
flowchart LR
  A[Audio input] --> B[Decode and prepare]
  B --> C[Noise/VAD stages where configured]
  C --> D[Wake phrase gate where enabled]
  D --> E[Optional owner verification]
  E --> F[Local faster-whisper STT path]
  F --> G[Assistant request path]
  G --> H[Text response]
  H --> I[Piper or Windows SAPI fallback]
```

The audited snapshot labels the UI microphone affordance as preview behavior; backend voice APIs exist separately. See [Voice architecture](docs/voice/architecture.md).

## Security and trust

The application includes local-client checks, tool policies, an approval service, filesystem/browser/desktop constraints, security headers and logging helpers. These components are not evidence of a completed security audit. The source audit explicitly records a JWT signature verification bypass and a default developer-user path. Treat the current deployment model as single-machine/local-user oriented; read [Security architecture](docs/security/architecture.md) before relying on these controls.

## Start here

This showcase repository is documentation-only and does not contain an application installer. For the audited source tree, read [installation and development setup](docs/engineering/setup.md), then consult the application source project's environment and release instructions. Never publish local environment files, credentials, databases, voice templates or recordings.

## Visual gallery

<p align="center"><a href="docs/gallery/index.md"><img src="assets/diagrams/system-overview.svg" alt="LOOSY source-backed system overview" width="48%"></a> <a href="docs/gallery/index.md"><img src="assets/diagrams/approval-lifecycle.svg" alt="LOOSY tool approval lifecycle" width="48%"></a></p>

No verified application screenshots were included in the supplied research archive. The gallery labels generated diagrams as illustrations, not product screenshots.

## Project information

- Documentation platform: [MkDocs Material](https://squidfunk.github.io/mkdocs-material/)
- Repository: [Mohanthamarai/LOOSY-AI](https://github.com/Mohanthamarai/LOOSY-AI)
- Publishing guide: [PUBLISHING.md](PUBLISHING.md)
- Documentation security notes: [SECURITY.md](SECURITY.md)
- License: see `LICENSE` if present in this repository.

When correcting a technical claim, include its source path and, where possible, test or runtime evidence. Do not describe planned work as complete.
