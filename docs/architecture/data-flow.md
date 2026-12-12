# Data flow

## Purpose

Trace common information and action paths while distinguishing retrieval from side-effecting execution.

## Information request

```mermaid
flowchart LR
  Q[User question] --> API[Chat API]
  API --> CLASS[Classifier / effect routing]
  CLASS --> PLAN[Planner or research path]
  PLAN --> RETRIEVE[Memory / knowledge retrieval when needed]
  RETRIEVE --> MODEL[Configured Ollama model]
  MODEL --> SYN[Response synthesis]
  SYN --> STORE[Conversation persistence]
  STORE --> CLIENT[Client response / stream]
```

## Action request

```mermaid
flowchart LR
  Q[User command] --> API[Chat or task API]
  API --> CLASS[Intent and effect classification]
  CLASS --> PLAN[Plan and parameter validation]
  PLAN --> POLICY[Security / risk policy]
  POLICY -->|safe| GATE[ToolGateway]
  POLICY -->|approval needed| APPROVE[Approval API and UI]
  APPROVE --> GATE
  GATE --> TOOL[Registered tool]
  TOOL --> RESULT[Result or error]
  RESULT --> TASK[Task and audit state]
  TASK --> RESPONSE[Response synthesis]
```

## Data classes

- **Request content:** text or audio and route-specific metadata.
- **Agent state:** messages, intent, planning state, tool requests and results.
- **Persistent records:** sessions/messages, tasks, memories, approvals, reminders, calendar and automation records.
- **Retrieved material:** memory or document chunks, subject to collection implementation and untrusted-document handling.

## Boundaries

Not every request traverses both flows. Voice APIs can perform transcription or pass recognized text onward. Provider integrations add network and credential boundaries. The diagrams summarize documented paths and should be rechecked against source before a major architecture change.
