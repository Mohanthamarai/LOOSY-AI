# Security architecture

## Purpose

Document the trust boundary and control components visible in source, including gaps that materially affect deployment.

## Boundary diagram

```mermaid
flowchart LR
  CLIENT[Local browser/client] -->|loopback boundary| API[FastAPI middleware]
  API --> AUTH[Current-user dependency]
  API --> AGENT[Agent / request path]
  AGENT --> GATE[ToolGateway]
  GATE --> POLICY[Filesystem / browser / desktop policy]
  GATE --> APPROVAL[Action-bound approval]
  APPROVAL -->|decision and revalidation| TOOL[Tool execution]
  API --> LOG[Request logs / audit records]
  TOOL --> DATA[(Local data and credentials)]
```

## Controls present in the audited snapshot

- Loopback/local-client checks and startup bind constraints.
- Security headers and configured content policy.
- SlowAPI rate-limiting infrastructure; endpoint coverage depends on decorators/configuration.
- Tool risk assessment, policy modules and approval lifecycle.
- Filesystem, browser and desktop operation constraints.
- Redaction/credential helper components and audit record models.

## Critical caveat

The source intelligence report records that JWT signature verification is bypassed in the current-user path and a seeded default developer identity is used. The local-only boundary is therefore central to the intended trust model. Do not expose this as a production multi-user service based only on these controls.

## Security status

These observations are source review findings, not a penetration test or security certification. See [Authentication](authentication.md), [Controls](controls.md) and [Known vulnerabilities](known-vulnerabilities.md).
