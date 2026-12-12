# Technology Stack

## Languages

- Python 3.11+; code targets 3.12 and was tested under Python 3.13 in this environment.
- JavaScript/CSS/HTML in the WebUI.
- YAML/TOML/SQL/Alembic configuration.

## Backend

- FastAPI and Uvicorn.
- Pydantic/Pydantic Settings.
- SQLAlchemy and Alembic.
- SlowAPI.
- Starlette middleware/static files.

## AI and agents

- Ollama local model server.
- Default model `llama3.1:8b`.
- LangChain/LangGraph.
- Local Ollama chat provider implementation.
- No active cloud LLM provider implementation.

## Databases and memory

- SQLite default.
- ChromaDB persistent local client.
- Local hash embedding function.
- Redis dependency/config exists, but active runtime usage was not established.

## Voice

- faster-whisper.
- SpeechRecognition fallback.
- pyttsx3 / Windows SAPI.
- PyAudio and SoundCard/WASAPI.
- OpenWakeWord.
- Optional webrtc VAD/noisereduce model support.
- NumPy and ONNX Runtime-like voice components where installed.

## Browser and desktop

- Playwright.
- PyAutoGUI/Pyperclip.
- Windows UI Automation and app registry/shortcut modules.
- pywin32-style/COM dependencies only where packaged.

## Integrations

HTTP/provider clients for Gmail, Google, Microsoft, Slack, Teams, Telegram, Discord, WhatsApp, GitHub, GitLab, Jira, Notion, Trello, Spotify, YouTube, and other directories listed in `app/integrations/`. Only configured providers are live.

## Web UI

- Plain HTML/CSS/JavaScript.
- Inline Three.js or 3D asset imports referenced by the WebUI.
- SSE, WebSocket, REST/Fetch API communication.
- Responsive V3 robot interface.

## Development and test

- pytest/pytest-asyncio/httpx.
- Ruff.
- Dockerfile.
- Alembic.
- PyInstaller Windows packaging.
- Inno Setup installer scripts.
