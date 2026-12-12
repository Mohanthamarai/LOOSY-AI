# Streaming and events

## Chat streaming

The audited chat API includes `POST /api/v1/chat/stream`. The route implementation determines whether responses use server-sent events or another streaming format; inspect the current route before implementing a client. Do not infer WebSocket transport from the word “stream”.

## Voice WebSocket

The voice pipeline source registers `WS /api/v1/voice/ws/stream` under the `/api/v1` voice prefix. Its message/event schema is route-specific and can include audio and status data. Confirm the current implementation and permissions before connecting.

## Event routes

An events router is mounted by the application. The supplied audit does not establish that all UI notifications use WebSockets; document each transport from its route implementation.

## Failure and cancellation

Clients should handle network interruption, server errors, task cancellation and incomplete streams. Streaming transport does not bypass the same request-boundary and authorization concerns documented in [Security](../security/architecture.md).
