# Product vision

## Purpose

The product idea is an assistant that can perceive requests through text or voice, reason with a local model and task graph, remember useful context, then act through tools under explicit policy boundaries.

## Design objectives from the project specification

1. Keep core model interaction local through Ollama.
2. Offer text and voice request paths with clear optional-dependency boundaries.
3. Use persistent conversation, task, memory, reminder and approval records.
4. Route consequential operations through policy checks and human approval.
5. Bring browser, desktop, filesystem and selected service integrations behind registered capabilities.
6. Expose capabilities through a local API and browser UI.

## Guiding principle

**Perceive. Reason. Remember. Act.** Each verb maps to an engineering concern: input processing, classification/planning, retrieval and persistence, and controlled tool execution. The phrase is a product framing; it does not imply that every modality or action has been verified on every supported machine.

## Source-backed boundaries

The audited runtime is local-machine oriented. Provider integrations and voice components rely on environment configuration. Multi-user and remote deployment are not established in the source snapshot. See [system architecture](../architecture/system.md) and [security posture](../security/architecture.md).
