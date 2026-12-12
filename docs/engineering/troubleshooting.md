# Troubleshooting

## API does not start

Check the backend revision’s configuration, dependency installation, database initialization and startup logs. Keep the bind on the intended loopback interface; remote binding is not established as a safe supported configuration.

## Chat reports model errors

Confirm the configured Ollama service is reachable from the application process and that the selected model is installed. Model selection and availability are environment-specific.

## Voice is unavailable

Check optional STT/TTS/wake-word packages, model assets, audio permissions and selected input/output devices. The Web UI microphone control in the audited snapshot is preview behavior; use the documented backend voice path.

## Browser/desktop actions fail

Check Playwright/browser binaries, URL or application policy, app allowlist, current UI state and pending approvals. CAPTCHA/MFA and dynamic pages can prevent unattended completion.

## Memory/document retrieval is empty

Confirm the relevant SQL/Chroma store and collection are initialized, ingestion succeeded and the supported parser handled the document. The local hash embedding implementation has no quality guarantee.

## Approval remains pending

Review the pending approval, expiry, action fingerprint and task state. A changed or expired action should not be executed under an old decision.
