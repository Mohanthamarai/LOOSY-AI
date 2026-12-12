# Tool registry and gateway

## Purpose

Document the named-capability boundary between agent proposals and tool side effects.

## Components

`backend/app/tools/registry.py` stores capability registrations and dispatches calls. `backend/app/tools/gateway.py` applies risk/policy checks and coordinates execution. Supporting policy modules live in `backend/app/security/`, including browser, desktop and filesystem checks; `backend/app/security/approvals.py` handles approval records.

## Flow

```mermaid
flowchart LR
  AGENT[Agent/controller proposal] --> REG[ToolRegistry]
  REG --> GATE[ToolGateway]
  GATE --> CHECK{Policy and risk}
  CHECK -->|Permitted| EXEC[Tool service]
  CHECK -->|Approval required| APPROVAL[Approval service]
  APPROVAL -->|Approved, claimed, revalidated| EXEC
  APPROVAL -->|Denied/expired| BLOCK[Blocked result]
  EXEC --> RESULT[Structured result/error]
```

## Inputs, outputs and errors

Inputs include tool name and structured parameters. Outputs are tool result/error objects or a pending/blocked approval state. Invalid tools, disallowed parameters, policy denials and execution errors should be distinguished by the caller.

## Security and status

Registry execution is documented as mediated by the gateway in the audited path. This is not evidence that every API route is gated. Source status: implemented in source; runtime behavior depends on each registered capability.
