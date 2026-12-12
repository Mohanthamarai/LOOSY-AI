# LOOSY 2.0.0 — Project Overview

## Evidence and scope

- Inspected repository: `D:\OLLAMA\lOOSY_NEW`
- The requested source path `D:\LOOSY\AI-LOOSY` was not present.
- Backend application entry: `backend/app/main.py`
- Package version: FastAPI application declares `2.0.0`; `backend/pyproject.toml` declares package `1.0.2`.
- Source snapshot contains substantial implemented backend, a self-hosted web UI, voice, desktop/browser automation, integrations, operations, memory, and test suites.

## Product vision

LOOSY is a local-first personal AI assistant for voice and text interaction that can answer, retrieve knowledge, execute approved local actions, control supported desktop applications, automate browser tasks, manage reminders/calendar items, and operate development tooling. The implementation is centered on Ollama and local persistence rather than cloud model providers.

## Problem statement

The project addresses fragmented assistant workflows by combining conversation, memory, voice, tool execution, approvals, browser and desktop control, messaging/integration, and task tracking in one local application.

## Main objectives

1. Run chat/reasoning on an Ollama model without a cloud API dependency.
2. Provide a voice pipeline with wake-word, VAD, STT, emotion, and TTS stages.
3. Enforce human approval and policy checks for sensitive tool actions.
4. Maintain persistent chat, memory, task, approval, reminder, and automation state.
5. Support local browser, desktop, filesystem, document, development, and selected service integrations.
6. Expose the system through a FastAPI API and a browser UI.

## Main target users

- Desktop users who want a personal voice/text assistant.
- Developers who want local automation and workspace tooling.
- Operators of a single-machine assistant who need approvals and diagnostics.

## Implemented vs planned

**Implemented evidence:** Ollama chat, LangGraph agent routing, SQLite persistence, ChromaDB local RAG/memory, FastAPI routes, browser/desktop/filesystem tools, voice pipeline, approval records, reminders/automations, WebUI, backup/diagnostics, and selected integrations.

**Partial evidence:** Third-party integrations exist but provider credential/configuration and live-service verification vary. Voice authentication has multiple implementations; production readiness depends on platform and model resources.

**Planned or uncertain:** A separate cloud model fleet is only legacy compatibility code, not active. Cross-machine deployment is blocked by local-only request middleware. PostgreSQL/Redis references are configuration/dependency-level, but the active default database is SQLite and Redis is not established as runtime architecture.
