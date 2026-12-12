# GitHub Documentation Website Plan

## Recommended repository presentation

1. Hero: local-first personal AI assistant, current version 2.0.0.
2. Architecture: verified Mermaid high-level diagram.
3. Feature grid: chat, voice, agents, memory, browser, desktop, integrations.
4. Safety: local-only, approvals, policy boundaries.
5. Quick start: Ollama + Python + SQLite + WebUI.
6. API: OpenAPI/runtime docs link.
7. Voice lifecycle.
8. Screenshots: use only validated captures.
9. Roadmap: evidence-based incomplete items.
10. Security: disclose JWT bypass before production use.

## Documentation structure

- `README.md`: short project summary and status.
- `docs/architecture.md`: system and agent diagrams.
- `docs/voice.md`: voice lifecycle and platform caveats.
- `docs/api.md`: route inventory and generated OpenAPI link.
- `docs/security.md`: boundaries and current gaps.
- `docs/memory.md`: SQL/Chroma architecture.
- `docs/testing.md`: pytest evidence and missing live tests.
- `docs/roadmap.md`: milestone plan.

## Visual assets

Use the V3 UI page and generated captures of:

- desktop UI
- task progress panel
- approval modal
- operations center
- model status
- voice diagnostics
- browser automation status

Do not invent screenshots or label candidate/build UI as released UI unless validated.
