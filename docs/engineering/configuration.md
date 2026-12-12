# Configuration and dependencies

## Configuration sources

The audited backend uses settings in `backend/app/core/config.py`, package/dependency declarations such as `backend/pyproject.toml`, and environment example material in the application repository. This documentation repository does not copy any `.env` file.

## Dependency groups

| Capability | Dependencies / external resource |
|---|---|
| API and persistence | FastAPI, Uvicorn, SQLAlchemy, Alembic and SQLite default |
| Local model | Ollama service and selected model |
| Agent graph | LangGraph/LangChain packages declared by backend |
| Semantic store | ChromaDB and local hash embedding implementation |
| Voice | faster-whisper, VAD/audio packages, optional wake-word and denoise packages, ONNX/TTS assets |
| Browser | Playwright and browser binaries |
| Desktop | Windows UI/process adapters and supported applications |
| Integrations | Provider credentials, OAuth and network connectivity |

Exact package versions should be read from the source revision’s package/lock files. Redis is not established as an active runtime component; PostgreSQL is not verified as the deployed store in the supplied research.

## Secret handling

Keep `.env`, tokens, credentials, voice templates, databases and support bundles private. Rotate exposed credentials and verify redaction before sharing logs.
