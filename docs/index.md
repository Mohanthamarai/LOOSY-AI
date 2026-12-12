<div class="loosy-hero">
<div class="loosy-hero__copy">
<p class="loosy-kicker">LOOSY | EMBODIED INTELLIGENCE | VERSION 2.0.0*</p>
<h1>Here. With you.</h1>
<p>A familiar presence, ready for your next thought. Explore the source-backed technical documentation for LOOSY, a local-first personal assistant.</p>
<p><a class="loosy-button" href="architecture/system/">Architecture</a> <a class="loosy-button loosy-button--quiet" href="gallery/">Visual gallery</a></p>
</div>
<div class="loosy-hero__art"><img src="assets/hero/loosy-hero.svg" alt="Original illustration of the ivory LOOSY robot companion"></div>
</div>

<p class="loosy-caption">Original brand illustration based on the supplied identity reference, not an application screenshot. Version metadata differs across audited package locations; see <a href="project/status/#version-ambiguity">project status</a>.</p>

## Explore the system

<div class="loosy-grid">
<div class="loosy-card"><h3>Architecture</h3><p>Trace the browser UI, FastAPI routes, agent workflow, tool boundary and storage.</p><a href="architecture/system/">Open system architecture -></a></div>
<div class="loosy-card"><h3>AI intelligence</h3><p>Understand classification, planning, graph routing, tool dispatch and recovery.</p><a href="intelligence/orchestration/">Open agent orchestration -></a></div>
<div class="loosy-card"><h3>Voice engine</h3><p>Follow audio input through optional wake handling, VAD, speech recognition and output.</p><a href="voice/architecture/">Open voice architecture -></a></div>
<div class="loosy-card"><h3>Controlled automation</h3><p>See how registered tools pass through policy and conditional approval.</p><a href="automation/tool-gateway/">Open the tool gateway -></a></div>
<div class="loosy-card"><h3>Memory and knowledge</h3><p>Review relational persistence, conversation context and document retrieval.</p><a href="memory/architecture/">Open memory architecture -></a></div>
<div class="loosy-card"><h3>Security posture</h3><p>Read the current trust boundary and known authentication gaps.</p><a href="security/architecture/">Open security architecture -></a></div>
</div>

## Evidence before claims

This site describes an inspected source snapshot. "Implemented" means code evidence exists; it does not guarantee a live, fully configured deployment. Voice hardware, external providers, browser and desktop paths, and model availability depend on the environment. The current-user path's JWT verification bypass is called out in the [security findings](security/known-vulnerabilities.md).

## Project snapshot

- Product identity: **LOOSY &mdash; Embodied Intelligence**; tagline: **Here. With you.**
- Version: source metadata includes 2.0.0; package metadata in the audited snapshot reports 1.0.2.
- Primary model path: local Ollama integration.
- Backend: FastAPI, SQLAlchemy, SQLite default and ChromaDB for local retrieval.
- Agent workflow: LangGraph-based graph with planning and guarded tool execution.
- Scope: documentation showcase only; this repository does not include application source code.

Research coverage and source relationships are summarized in the [curated evidence map](research/evidence-map.md). Nine maintained Mermaid diagrams are catalogued in the [diagram library](diagrams/index.md).
