# Agent orchestration

## Purpose

Describe the documented request-to-tool orchestration path and its control points.

```mermaid
flowchart TD
  INPUT[Text or transcribed voice] --> EFFECT[Information/action classification]
  EFFECT --> INTENT[Domain and capability routing]
  INTENT --> PLAN[Planner and graph state]
  PLAN --> VALID{Parameters and capability valid?}
  VALID -->|No| CLARIFY[Ask for missing details]
  VALID -->|Yes| POLICY[Risk and security checks]
  POLICY --> GATE[Tool registry and gateway]
  GATE -->|Approval required| HUMAN[Approval decision]
  HUMAN -->|Approved and revalidated| RUN[Execute tool]
  HUMAN -->|Denied or expired| STOP[Return blocked result]
  GATE -->|Allowed| RUN
  RUN --> VERIFY[Result handling / verification where wired]
  VERIFY --> SYNTH[Synthesize response]
  CLARIFY --> SYNTH
  STOP --> SYNTH
```

## Execution stages

1. The API creates the relevant request/context state.
2. Deterministic effect classification and domain classification guide the route.
3. Planning proposes one or more actions and checks required arguments/capabilities.
4. The graph/controller dispatches named tools through the registry and gateway.
5. Policy can allow, block or require approval. The approval service binds a decision to an action fingerprint and supports expiry/one-time claim in the audited path.
6. Tool output or failure is attached to task/request state and synthesized for the user.

## Sources and dependencies

`backend/app/agents/graph.py`, `classifier.py`, `planner.py`, `backend/app/services/task_orchestrator.py`, `backend/app/tools/registry.py`, `gateway.py` and `backend/app/security/approvals.py`. Model-backed planning uses the configured Ollama path; tool behavior depends on capability modules and operating environment.

## Failure handling

Missing parameters can return a clarification. Policy denial, approval rejection/expiry, tool errors and task cancellation have distinct outcomes. Retries are bounded/eligibility-dependent; do not imply automatic repair for every tool category.
