# API architecture

## Purpose

Explain how route groups are assembled and where API contract details live.

## Router registration

`backend/app/main.py` mounts the majority of routers with the `/api/v1` prefix and mounts the providers router separately. The source snapshot includes chat, knowledge, voice, TTS, desktop, integrations, system, intent, metrics, approvals, tasks, calendar/reminders, development, messaging, automations, notifications, browser, events, setup, models, operations, diagnostics and backup groups.

## Lifecycle

```mermaid
sequenceDiagram
  participant Client
  participant Middleware
  participant Router
  participant Service
  participant Store as Database / provider
  Client->>Middleware: HTTP request or stream
  Middleware->>Router: Apply configured boundary and dispatch
  Router->>Service: Validate and invoke domain operation
  Service->>Store: Read or persist state as needed
  Store-->>Service: Data or error
  Service-->>Router: Domain result
  Router-->>Client: JSON, stream or error response
```

## API styles

The inspected project includes JSON request/response routes, chat streaming and a voice-pipeline WebSocket route. Event delivery details vary by router; this documentation does not assume a WebSocket transport for every event stream.

## Contract and security

Use the examples and route group inventory in [Endpoints](../api/endpoints.md). Route availability is not equivalent to authorization; review [Authentication and permissions](../security/authentication.md) and the security gap notes before exposing a service.
