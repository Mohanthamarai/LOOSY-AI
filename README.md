<div align="center">
  <img src="assets/logo/loosy-logo.svg" alt="LOOSY &mdash; Embodied Intelligence" width="520">
  <p><strong>Here. With you.</strong><br>A familiar presence. Ready for your next thought.</p>
  <p><code>LOOSY &mdash; Embodied Intelligence</code> &nbsp;|&nbsp; Showcase version 2.0.0* &nbsp;|&nbsp; Windows-oriented, local-first assistant</p>
  <p><a href="https://mohanthamarai.github.io/LOOSY-AI/">Documentation</a> | <a href="docs/architecture/system.md">Architecture</a> | <a href="docs/project/feature-inventory.md">Technical details</a></p>
  <img src="assets/hero/loosy-hero.svg" alt="Original LOOSY companion illustration: an ivory robot with a dark faceplate and warm Ember eyes" width="720">
</div>

<p align="center"><sub>Original brand illustration guided by the supplied LOOSY identity reference. It is not an application screenshot. *Version metadata differs across audited package locations; see <a href="docs/project/status.md#version-ambiguity">version note</a>.</sub></p>

> This repository is a documentation and showcase project. It does not distribute or modify the LOOSY application source. Technical descriptions below are based on the inspected source snapshot and supplied research, with implementation status qualified separately from runtime validation.

## LOOSY &mdash; Embodied Intelligence

LOOSY is a local-first personal assistant with a conversational web interface, a FastAPI backend, an Ollama model path, a LangGraph workflow, voice services, persistent context and registered automation tools. The product identity centers on a friendly robotic companion; the implementation remains a software system whose optional models, devices, providers and tools depend on local configuration.

## Explore

| Area | Documentation |
|---|---|
| Overview and project status | [Introduction](docs/overview/introduction.md), [Status](docs/project/status.md) |
| Architecture | [System overview](docs/architecture/system.md), [Data flow](docs/architecture/data-flow.md) |
| AI intelligence | [Orchestration](docs/intelligence/orchestration.md), [Planning](docs/intelligence/planning.md) |
| Voice engine | [Voice architecture](docs/voice/architecture.md), [STT](docs/voice/stt.md) |
| Automation | [Tool gateway](docs/automation/tool-gateway.md), [Approval](docs/automation/approval.md) |
| Memory | [Memory and RAG](docs/memory/architecture.md), [Database](docs/memory/database.md) |
| Security | [Security overview](docs/security/architecture.md), [Known vulnerabilities](docs/security/known-vulnerabilities.md) |
| API and engineering | [Endpoints](docs/api/endpoints.md), [Setup](docs/engineering/setup.md), [Testing](docs/engineering/testing.md) |
| Visuals and research | [Gallery](docs/gallery/index.md), [Evidence map](docs/research/evidence-map.md) |

## System architecture

![Source-backed LOOSY system architecture](assets/diagrams/system-architecture.svg)

The diagram summarizes inspected component boundaries. It does not imply every optional path is configured or operational.

## Product states and voice

![Original companion visualization for Idle, Listening, Thinking and Speaking states](assets/animations/robot-states.gif)

The states correspond to labels found in the inspected UI code. This illustration is a design visualization, not proof of an animation currently rendered by the application. The separate [voice pipeline](assets/diagrams/voice-pipeline.svg) distinguishes backend audio processing from the Web UI microphone preview behavior.

## AI workflow and controlled tools

![LOOSY agent lifecycle visualization](assets/animations/agent-thinking.gif)

![Tool approval workflow](assets/diagrams/tool-execution.svg)

A plan and an executed tool call are distinct. The gateway validates registered actions and may require approval. Approval conditions and verification coverage vary by tool; see [automation](docs/automation/tool-gateway.md).

## Memory and security

| Memory and retrieval | Security boundaries |
|---|---|
| ![Memory architecture](assets/diagrams/memory-architecture.svg) | ![Security boundaries](assets/diagrams/security-boundaries.svg) |

The inspected memory path includes SQL persistence and local hash-vector embeddings for Chroma retrieval. The source snapshot also contains a JWT signature verification bypass and a default development identity path. Do not expose the audited service as a trusted multi-user deployment without addressing the findings in the [security review](docs/security/known-vulnerabilities.md).

## Implementation status

| Capability | Status in inspected source | Qualification |
|---|---|---|
| FastAPI service and browser UI | Implemented | Source presence does not establish a running deployment. |
| Ollama model integration and LangGraph agent path | Implemented | Model availability, output quality and request coverage vary. |
| Voice input/output services | Partial | Optional dependencies, hardware and the distinction between UI preview and backend routes matter. |
| Voice identity experiments | Experimental | Not production-validated for enrollment or anti-spoof performance. |
| Browser, desktop and filesystem automation | Partial | Environment, allowlists, permissions and approval policy constrain execution. |
| SQL persistence, memory and retrieval | Implemented / partial | Retrieval uses local hash embeddings; semantic quality is not benchmarked. |
| Provider integrations | Partial | Credentials and live provider behavior vary. |
| Postgres/Redis production deployment | Not verified | Active runtime role and deployment scope are not established. |
| Multi-user authentication | Planned | Auth limitations are documented; no secure remote readiness is claimed. |

See the detailed [feature inventory](docs/project/feature-inventory.md) and [status definitions](docs/project/status.md).

## Technical reference

- API base path: `/api/v1`; inspected chat request fields include `message`, optional `session_id` and optional `voice_audio_b64`.
- Voice WebSocket route in the inspected source: `/api/v1/voice/ws/stream`.
- Default model provider path: local Ollama integration; the inspected configuration defaults to `llama3.1:8b`.
- Core stack: Python, FastAPI, SQLAlchemy, SQLite default, ChromaDB, LangGraph, browser UI and optional local voice components.
- Reproducible documentation assets: `python scripts/generate_visuals.py` (requires Pillow; see `requirements-assets.txt`).

See [API endpoints](docs/api/endpoints.md), [configuration](docs/engineering/configuration.md) and the audited [Project Intelligence](PROJECT_INTELLIGENCE.md) for details and limitations.

## Screenshots

No verified application screenshot was supplied. The image in the visual reference is a conceptual brand image viewed inside a browser, not a capture of LOOSY's application UI. The [gallery](docs/gallery/index.md) labels original illustrations and architecture diagrams accordingly.

## Documentation site

The complete MkDocs Material site is in [`docs/`](docs/index.md), configured by [`mkdocs.yml`](mkdocs.yml). It includes architecture, AI intelligence, voice, automation, memory, security, API, engineering, roadmap, curated diagrams and a responsive visual gallery.

---

<sub>Here. With you. | LOOSY &mdash; Embodied Intelligence</sub>
