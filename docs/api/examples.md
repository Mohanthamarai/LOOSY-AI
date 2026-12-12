# Request and response examples

These examples illustrate the documented chat API shape. Confirm the exact schema against the matching application revision’s OpenAPI before using a client integration.

## Submit a chat message

```http
POST /api/v1/chat/completions
Content-Type: application/json
```

```json
{
  "message": "Summarize the current task status",
  "session_id": "<existing-session-id-or-null>"
}
```

Response fields depend on the route’s response model and version. Do not assume this example includes every required field or that it triggers a particular tool.

## Request transcription

Voice transcription routes accept audio data in the format defined by the running API schema. The precise multipart/body encoding varies by route; fetch `/openapi.json` from a compatible local server instead of copying an unverified payload format.

## Approval actions

Pending tool approvals are listed through the approval router and decided by an approval-specific endpoint. Approval IDs and action payloads are instance-specific; never publish live values or use a stale approval decision.
