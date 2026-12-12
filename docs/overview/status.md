# Project status

## Purpose

Status is tied to the audited source snapshot and supplied research. It is not a release certification.

## Summary

| Area | Current evidence status |
|---|---|
| Local API, UI and chat flow | Implemented in source |
| Local Ollama model integration | Implemented in source; live model availability not verified here |
| Agent classification, planning and graph | Implemented in source; path varies by request |
| Tool registry, gateway and approvals | Implemented in source; do not infer every route is gated |
| Voice pipeline | Partial; UI mic preview and backend voice API are separate |
| Voice identity | Partial; device and production readiness unverified |
| Browser automation | Implemented with browser/runtime constraints |
| Desktop automation | Partial; Windows and app allowlist dependent |
| Memory and RAG | Implemented; embeddings use local hash functions |
| Third-party integrations | Partial; credentials and live service checks needed |
| Multi-user authentication, cloud model routing and remote deployment | Planned or not verified |

## Version caveat

App metadata and health reporting identify LOOSY as 2.0.0 in the research snapshot; `backend/pyproject.toml` reports 1.0.2. The discrepancy should be reconciled before release labeling.

## Security caveat

The supplied source audit reports a JWT verification bypass and a default developer identity. Treat the application as local-user oriented and review [Known vulnerabilities](../security/known-vulnerabilities.md).

## Evidence links

See the [feature inventory](../project/feature-inventory.md), [historical testing report](../engineering/testing.md), and [project intelligence](../project-intelligence.md).

