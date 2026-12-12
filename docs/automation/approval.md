# Human approval workflow

## Purpose

Describe how a consequential tool call can pause for a human decision.

## Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Proposed
  Proposed --> Assessed
  Assessed --> Executing: policy permits
  Assessed --> Pending: approval required
  Pending --> Claimed: approved and action matches
  Pending --> Denied: denied
  Pending --> Expired: TTL elapsed
  Claimed --> Revalidated
  Revalidated --> Executing: checks pass
  Revalidated --> Denied: checks changed/failed
  Executing --> Complete
  Executing --> Failed
  Denied --> [*]
  Expired --> [*]
  Complete --> [*]
  Failed --> [*]
```

The source audit describes fingerprint-bound approvals, expiry, one-time claim/consumption and policy revalidation in `backend/app/security/approvals.py` and `backend/app/tools/gateway.py`. Pending approval routes are in `backend/app/api/tool_approvals.py`; voice challenge handling is separate.

## Inputs and outputs

A decision is associated with a specific proposed action. Outcomes include approved, denied, expired, cancelled or failed revalidation. The action should not silently change between approval and execution.

## Limitations

This approval mechanism does not substitute for API authentication or protect against local process compromise. Audit every tool surface when adding capabilities.
