# Testing and verification

## Supplied application test evidence

The research snapshot reports that `python -m pytest -q` completed in the backend directory. Two voice integration tests were skipped because STT was unavailable; deprecation warnings were reported for dependencies including FastAPI/Starlette, cryptography usage in PDF support and Chroma’s local hash embedding constructor. The audit did not establish an exact collected test count.

This is historical evidence from the supplied project research. The application test suite was not rerun as part of creating this documentation repository.

## Areas covered by the reported suite

The research lists agent graph, cognitive routing, conversation, integrations, model manager, architecture, voice security, event API, operations, release hardening, provider/messaging, orchestration, planner, rate limits, voice/STT, tool registry, universal effects, browser and filesystem stages.

## Not verified

No live Ollama generation, microphone/speaker hardware, live browser/desktop action, external OAuth/provider operation, production deployment, penetration test or application secret scan is claimed here.

## Documentation validation

The documentation validation report records repository checks separately from the source application’s historical test evidence. See [Validation report](../reports/documentation-validation.md).

