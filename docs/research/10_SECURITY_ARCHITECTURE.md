# Security Architecture

## Authentication

The active FastAPI dependency `get_current_user` does not verify JWT credentials; it resolves the fixed default developer user. JWT creation and settings exist, but normal endpoint authentication is bypassed. This is the most significant security gap for multi-user/network deployment.

## Authorization

Admin authorization checks `is_admin` or owner email. Tool approvals use separate per-user pending records and exact action fingerprints.

## Local-only boundary

Middleware rejects non-loopback clients. Startup refuses non-loopback Uvicorn binding when JWT bypass is active.

## Input protection

`sanitize_user_input`:

- truncates to 4000 characters
- strips control characters
- flags prompt-injection patterns
- wraps suspicious input as untrusted data

## Sensitive actions

The ToolGateway performs tool lookup, parameter validation, risk assessment, path policy, confirmation requirements, fingerprint binding, and approval storage.

Risk levels are defined by `backend/app/tools/base.py`: SAFE, LOW, MEDIUM, HIGH, CRITICAL.

## Browser/desktop/filesystem

- Browser domain allowlist and URL policy.
- Downloads disabled by default.
- Local test access disabled by default.
- Built-in safe application aliases; arbitrary executables are not accepted.
- Power delay minimum/maximum.
- Real-path and workspace-root checks for filesystem tools.

## Secret management

The settings system generates a random JWT secret if none is configured. `.env` configuration is read per settings model. Credential clients/store implementations exist, but actual credential values must not be copied into documentation.

## Voice security

- Master voice template encrypted locally with machine entropy/DPA PI.
- PIN and challenge routes.
- Pre-transcribed voice requests are marked unauthorized.
- Sensitive voice actions require challenge/approval handling.

## Security gaps

1. JWT bypass in `get_current_user`.
2. Default fixed user seeded in development.
3. In-process approval confirmation in legacy intent router could be weaker than ToolGateway fingerprint flow.
4. No verified multi-user session isolation beyond SQL IDs.
5. Support bundle and backup operations need strict privacy review.
6. Third-party OAuth credentials are environment-dependent and not locally verified.
7. CSP/UI-specific inline exception is intentional for self-hosted V3 UI.

## Audit and logs

- SQL `AuditLog` model exists.
- HTTP request middleware logs method/path/status/latency/user claim only as best-effort.
- Voice diagnostics and activity logs exist.
- Browser, approval, and operation actions maintain operational records.
