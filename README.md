<div align="center">
  <img src="assets/logo/loosy-symbol.svg" alt="LOOSY companion symbol" width="76">
  <h1>LOOSY — Embodied Intelligence</h1>
  <p><strong>Here. With you.</strong><br>A familiar presence. Ready for your next thought.</p>
  <p><strong>Application UI label: V.03</strong>  |  <strong>Documentation showcase: 2.0.0</strong></p>
  <p><a href="docs/architecture/system.md">Architecture</a>  |  <a href="docs/index.md">Documentation</a>  |  <a href="docs/api/endpoints.md">Technical details</a></p>
  <img src="assets/hero/loosy-hero.svg" alt="Original LOOSY ivory robot brand illustration with a dark faceplate and warm Ember eyes" width="720">
  <p><sub>Original SVG brand illustration; not an application screenshot.</sub></p>
</div>

> This repository is a documentation showcase. It does not distribute or modify the LOOSY application source. Technical descriptions reflect the inspected source snapshot and supplied research, with implementation status distinguished from runtime validation.

## At a glance

LOOSY is a Windows-oriented, local-first personal assistant with a browser interface, FastAPI backend, Ollama model path, LangGraph workflow, voice services, persistent context and registered automation tools. Optional models, devices, providers and tools depend on local configuration.

## Explore

| Area | Documentation |
|---|---|
| Overview and project status | [Introduction](docs/overview/introduction.md), [Status](docs/project/status.md) |
| Architecture | [System overview](docs/architecture/system.md), [Data flow](docs/architecture/data-flow.md) |
| AI intelligence | [Orchestration](docs/intelligence/orchestration.md), [Planning](docs/intelligence/planning.md) |
| Voice engine | [Voice architecture](docs/voice/architecture.md), [Speech recognition](docs/voice/stt.md) |
| Automation | [Tool gateway](docs/automation/tool-gateway.md), [Approval](docs/automation/approval.md) |
| Memory | [Memory and RAG](docs/memory/architecture.md), [Database](docs/memory/database.md) |
| Security | [Security architecture](docs/security/architecture.md), [Controls](docs/security/controls.md) |
| API and engineering | [Endpoints](docs/api/endpoints.md), [Setup](docs/engineering/setup.md), [Testing](docs/engineering/testing.md) |
| Visuals and research | [Gallery](docs/gallery/index.md), [Evidence map](docs/research/evidence-map.md) |

## System architecture

![Source-backed LOOSY system architecture](assets/diagrams/system-architecture.svg)

This diagram summarizes inspected component boundaries. It does not imply every optional path is configured or operational.

## Companion states and voice

![Illustrative Idle, Listening, Thinking and Speaking companion states](assets/animations/robot-states.gif)

The state names match labels in the inspected Web UI. This documentation animation illustrates those states; it does not claim the application renders this animation. The [voice pipeline](assets/diagrams/voice-pipeline.svg) distinguishes optional backend audio stages from the Web UI microphone preview behavior.

## AI workflow and controlled tools

![LOOSY agent lifecycle illustration](assets/animations/agent-thinking.gif)

![Source-backed tool execution and approval workflow](assets/diagrams/tool-execution.svg)

A proposed plan and an executed tool call are distinct. The gateway validates registered actions and may require approval. Approval conditions and verification coverage vary by tool; see [automation](docs/automation/tool-gateway.md).

## Memory and security posture

![Source-backed memory and retrieval architecture](assets/diagrams/memory-architecture.svg)

The inspected memory path uses SQL persistence and ChromaDB retrieval with local hash embeddings; retrieval quality has not been benchmarked. Security controls and authorization require review before shared or remote deployment. The [security documentation](docs/security/architecture.md) retains the technical findings. This README intentionally omits vulnerability implementation details; do not publish secrets, private deployment data or exploit reproductions here.

## Implementation status

| Capability | Status in inspected source | Qualification |
|---|---|---|
| FastAPI service and browser UI | Implemented | Source presence does not establish a running deployment. |
| Ollama model integration and LangGraph agent path | Implemented | Model availability, output quality and request coverage vary. |
| Voice input and output services | Partial | Optional dependencies and hardware affect runtime; the Web UI mic control is preview behavior. |
| Voice identity paths | Experimental | Enrollment and anti-spoof behavior are not production-validated. |
| Browser, desktop and filesystem automation | Partial | Environment, allowlists, permissions and approval policy constrain execution. |
| SQL persistence, memory and retrieval | Implemented / partial | Local hash embeddings are used; semantic quality is not benchmarked. |
| Provider integrations | Partial | Credentials and live provider behavior vary. |
| Multi-user authentication | Planned | Remote readiness has not been established. |
| PostgreSQL or Redis production deployment | Not verified | Active runtime role and deployment scope are not established. |

See the detailed [feature inventory](docs/project/feature-inventory.md) and [status definitions](docs/project/status.md).

## Technical reference

- API prefix for most application routers: `/api/v1`; provider routes are mounted separately.
- The inspected chat request schema includes required `message`, optional `session_id` and optional `voice_audio_b64` fields.
- The voice-pipeline WebSocket route is `/api/v1/voice/ws/stream` in the inspected mount configuration.
- The audited backend configuration defaults to the local Ollama model `llama3.1:8b`; availability depends on the local environment.
- Core technologies include Python, FastAPI, SQLAlchemy, SQLite as the configured default, ChromaDB and LangGraph, with optional local voice components.
- Regenerate documentation visuals with `python scripts/generate_visuals.py` after installing Pillow from `requirements-assets.txt`.

See the [API reference](docs/api/endpoints.md), [configuration guide](docs/engineering/configuration.md) and [Project Intelligence](PROJECT_INTELLIGENCE.md) for implementation evidence and qualifications.

## Version identifiers

- **Application UI label:** `V.03`.
- **Documentation showcase:** `2.0.0`; this is the version label for this documentation repository.
- **Audited backend metadata:** `backend/app/core/version.py` and `backend/pyproject.toml` report `1.0.2`; the project audit also records a `2.0.0` health/version label.

These identifiers come from different artifacts. Their relationship has not been verified, so this README does not treat them as equivalent release versions. See [project status](docs/project/status.md#version-ambiguity).

## Application screenshot

No verified application screenshot file was accessible in this checkout or the accessible attachment files. The image shared in the conversation is a visual reference, not a confirmed capture of the running LOOSY application. No screenshot has been fabricated, and `assets/screenshots/loosy-app.png` has not been created. The original robot SVG above is labelled as brand illustration; see the [screenshot inventory](docs/gallery/screenshot-inventory.md).

## Documentation site

The MkDocs Material source is in [`docs/`](docs/index.md), configured by [`mkdocs.yml`](mkdocs.yml). It covers architecture, AI intelligence, voice, automation, memory, security, API, engineering, roadmap, curated Mermaid diagrams and the visual gallery.

---

<p align="center"><strong>Here. With you.</strong>  |  LOOSY — Embodied Intelligence</p>
