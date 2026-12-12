# Intent classification

## Purpose

Separate the request-effect decision from domain/capability classification, two related but distinct operations in the inspected source.

## Request effect

`backend/app/core/request_effect.py` contains a deterministic `classify_request_effect(text)` path used to distinguish information-seeking requests from requests that may change state. This is a guard/routing signal, not proof that every natural-language intention is classified correctly.

## Domain intent

`backend/app/agents/classifier.py` supplies domain and capability classification used by the agent workflow. The classifier helps select a relevant handling path; supported capabilities and parameter validation still constrain execution.

## Example lifecycle

```mermaid
flowchart LR
  TEXT[User message] --> EFFECT{Information or action?}
  EFFECT -->|Information| ANSWER[Answer / research path]
  EFFECT -->|Action| DOMAIN[Classify domain and capability]
  DOMAIN --> PARAMS{Required information present?}
  PARAMS -->|No| ASK[Clarify]
  PARAMS -->|Yes| PLAN[Plan action]
```

## Limitations

The deterministic effect classifier does not replace endpoint authorization or tool policy. Classification errors are possible; the gateway and tool-specific validation remain important boundaries.
