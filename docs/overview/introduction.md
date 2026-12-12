# Introduction

## Purpose

LOOSY is a personal assistant project that brings text and voice interaction, local model reasoning, persistent context and controlled automation into one desktop-oriented system.

## Product shape

The inspected application is organized as a Python backend with FastAPI routes and a browser-based interface. Requests can use a configured local Ollama model and a LangGraph-based agent workflow. Tool operations are registered and dispatched through a gateway with policy and approval services. SQLAlchemy persistence and ChromaDB support application state, memory and document retrieval.

## What this repository contains

This GitHub repository is the technical showcase: README, MkDocs website, source-backed diagrams and engineering notes. It does not contain the application code or claim that a public deployment is available.

## How to read status

- **Implemented:** source contains a wired path for the described capability.
- **Partial:** source exists but runtime setup, optional dependencies, platform support or validation are incomplete.
- **Experimental:** a candidate path exists with limited verification.
- **Planned:** described as future work in the research snapshot.
- **Not verified:** the available source or test evidence does not establish the behavior.

See [Project status](status.md) and [Feature inventory](../project/feature-inventory.md).

## Evidence

The supplied research records inspection of `D:\OLLAMA\lOOSY_NEW`, with the FastAPI entry at `backend/app/main.py`. Main cross-cutting references include `backend/app/agents/graph.py`, `backend/app/tools/gateway.py`, `backend/app/core/llm.py`, `backend/app/services/memory.py` and `backend/app/api/voice_pipeline.py`.
