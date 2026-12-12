# Frontend architecture

## Purpose

Describe the browser UI included with the application source snapshot.

## Overview

The UI is a static HTML/CSS/JavaScript application served by FastAPI. The inspected source uses vanilla JavaScript, bridge/state modules and a Three.js scene; no React/Vue build framework is declared in the audited backend package. The UI communicates with same-origin API routes.

## Main files

| File | Role |
|---|---|
| `backend/app/webui/index.html` | Application shell, controls, drawers and state containers |
| `backend/app/webui/styles.css` | Layout, responsive styles and visual states |
| `backend/app/webui/app.js` | UI interaction and application state |
| `backend/app/webui/loosy-backend-bridge.js` | Backend communication bridge |
| `backend/app/webui/robot-scene.js` | Three.js/WebGL robot scene |
| `backend/app/webui/agent-state.js`, `agent-bridge.js` | Agent state and related UI bridge behavior |

## Flow and state

The shell loads scripts and calls same-origin APIs for chat, operations and diagnostics. Stream or event behavior is described by the API modules; the robot animation is a visual state display, not proof of agent work. The inspected microphone control is explicitly preview behavior and does not establish live browser microphone capture.

## Responsive design and accessibility

The application UI has responsive styling and visual state cues in the source. A complete independent accessibility audit was not part of the source research. The documentation site’s accessibility treatment is described in [Visual gallery](../gallery/index.md).

## Limitations

No validated application screenshot was supplied. The documentation gallery therefore uses original explanatory diagrams and clearly labels them as illustrations.
