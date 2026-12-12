# API error handling

## Purpose

Describe error categories clients should expect without inventing a global error schema.

## Common categories

- Input validation errors from FastAPI/Pydantic.
- Authentication/current-user or local-boundary rejection.
- Unsupported operation, missing capability or missing parameters.
- Policy denial or pending/expired/denied approval.
- Provider, model, audio device, browser or desktop dependency errors.
- Persistence and internal service errors.

## Client behavior

Check HTTP status and structured response fields for the specific endpoint. Treat a pending approval as an unfinished action, and do not retry non-idempotent operations blindly after a timeout. Preserve correlation/task IDs where returned.

## Contract limitation

A shared error envelope was not established across all router groups in the supplied research. Verify each route’s response model in source or OpenAPI before relying on a common schema.
