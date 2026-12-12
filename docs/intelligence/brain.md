# Agent brain

## Purpose

Explain the orchestration components without treating every agent-named file as active for every request.

## Active path evidence

The inspected path includes API entry, request-effect and intent classification, LangGraph workflow state, planner/controller components, registered tools and response synthesis. `backend/app/agents/brain.py` is described in the source audit as a dormant compatibility router; do not present it as the universal runtime brain.

## Component responsibilities

| Component | Responsibility | Evidence path |
|---|---|---|
| Effect classifier | Distinguish information requests from action requests | `backend/app/core/request_effect.py` |
| Intent classifier | Route request to a domain/capability | `backend/app/agents/classifier.py` |
| Planner | Build and validate structured steps | `backend/app/agents/planner.py` |
| Graph | Connect state and agent/controller nodes | `backend/app/agents/graph.py` |
| Task orchestration | Track long-running work and approvals | `backend/app/services/task_orchestrator.py` |
| Gateway | Apply tool policy and approval behavior | `backend/app/tools/gateway.py` |
| Synthesizer | Return a user-facing response | `backend/app/agents/synthesizer.py` |

## Inputs and outputs

Inputs include a user message, conversation context and available tool descriptions. Outputs can include a direct answer, clarification request, task update, tool call result or blocked-action explanation. The exact shape depends on the endpoint and graph branch.

## Limitations

A collection of agent modules is not evidence of a fully autonomous multi-agent runtime. Model availability, plan quality and result verification are environment- and task-dependent.
