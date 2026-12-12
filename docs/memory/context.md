# Conversation context

## Purpose

Describe short-term conversation state as separate from long-term memory and knowledge retrieval.

## Structured conversation state

Chat sessions and messages are stored through SQLAlchemy models. API routes create/list sessions and retrieve messages. The active request may pass message history or selected context to the agent/model path; exact context window and pruning behavior depend on the route and service implementation.

References: `backend/app/api/chat.py`, `backend/app/models/`, `backend/app/services/memory.py` and conversation agent modules.

## Inputs and outputs

A new message is associated with a session. The API responds with message/result metadata and may stream generated text. Persisted history can be retrieved through session routes.

## Limitations and privacy

Do not assume unlimited conversation retention or a specific context-window size without checking the running configuration. Session/message databases may contain personal information and must not be published as documentation examples.
