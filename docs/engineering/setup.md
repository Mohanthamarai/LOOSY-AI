# Installation and development setup

## Scope

This guide summarizes the audited application environment. The showcase repository contains documentation only; it does not bundle the application or installer.

## Prerequisites

- A supported Windows environment for desktop/audio features.
- Python version and package constraints from the matching `backend/pyproject.toml` and requirements files.
- Ollama installed and a configured local model available for model-backed features.
- Optional voice packages/models, Playwright/browser binaries and provider credentials for related capabilities.

## Source-project workflow

1. Obtain the LOOSY application source from its authorized project location.
2. Read the source project’s own installation/release notes for the exact revision.
3. Create and activate a virtual environment.
4. Install the backend dependencies using that revision’s declared package manager.
5. Configure a private local environment from the project’s example settings; do not copy real secrets into issue reports.
6. Start Ollama and ensure the configured model is available.
7. Run the documented backend startup command and check its health endpoint.
8. Open the local UI route after confirming the service bind remains local.

Exact commands are intentionally not fabricated because this showcase does not contain the application’s current environment examples or executable source.

## Security warning

The audited current-user JWT path has a verification bypass. Keep the application on the intended local-machine boundary and do not expose it as a remote multi-user service.
