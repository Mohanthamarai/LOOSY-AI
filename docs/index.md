<div class="loosy-hero">
<div>
<p class="loosy-kicker">Perceive · Reason · Remember · Act</p>
<h1>LOOSY</h1>
<p>Intelligence Beyond Conversation. A local-first assistant architecture combining voice, agents, memory and guarded automation.</p>
<p><span class="loosy-pill">Local-first</span><span class="loosy-pill">Source-backed</span><span class="loosy-pill">Human approval</span></p>
</div>
</div>

## Explore the system

<div class="loosy-grid">
<div class="loosy-card"><h3>Architecture</h3><p>Trace the browser UI, FastAPI routes, agent workflow, tool boundary and storage.</p><a href="architecture/system.md">Open system architecture →</a></div>
<div class="loosy-card"><h3>AI intelligence</h3><p>Understand classification, planning, graph routing, tool dispatch and error paths.</p><a href="intelligence/orchestration.md">Open agent orchestration →</a></div>
<div class="loosy-card"><h3>Voice engine</h3><p>Follow audio input through wake handling, VAD, speech recognition and speech output.</p><a href="voice/architecture.md">Open voice architecture →</a></div>
<div class="loosy-card"><h3>Controlled automation</h3><p>See how registered tools are routed through policy and approval checks.</p><a href="automation/tool-gateway.md">Open the tool gateway →</a></div>
<div class="loosy-card"><h3>Memory and knowledge</h3><p>Review relational persistence, conversation memory and document retrieval.</p><a href="memory/architecture.md">Open memory architecture →</a></div>
<div class="loosy-card"><h3>Security posture</h3><p>Read the current trust boundary and known authentication gaps.</p><a href="security/architecture.md">Open security architecture →</a></div>
</div>

## Evidence before claims

This site describes an inspected source snapshot. “Implemented” means code evidence exists; it does not guarantee a live, fully configured deployment. Voice hardware, external providers, browser and desktop paths, and model availability depend on the environment. The current-user path’s JWT verification bypass is called out explicitly in the [security findings](security/known-vulnerabilities.md).

## Project snapshot

- Product: LOOSY 2.0.0 (application metadata); package metadata in the audited snapshot reports 1.0.2.
- Primary model path: local Ollama integration.
- Backend: FastAPI, SQLAlchemy, SQLite default and ChromaDB for local retrieval.
- Agent workflow: LangGraph-based graph with planning and guarded tool execution.
- Scope: documentation showcase only; this repository does not include application source code.

## Read the source research

All 16 supplied research documents are retained in [Research archive](research/index.md). All 15 supplied Mermaid files are retained in the [diagram library](diagrams/index.md). The audit source and feature statuses are summarized in [Project Intelligence](project-intelligence.md).

