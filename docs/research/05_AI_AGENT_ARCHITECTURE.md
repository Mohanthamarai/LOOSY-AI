# AI Brain and Agent Architecture

## Request sequence

1. The chat/voice API sanitizes input or receives a pre-transcribed transcript.
2. Session and user context are resolved.
3. Greeting fast-path may return a deterministic response.
4. The LangGraph classifier determines intent, effect, domain, operation, tier, and next node.
5. Conversation requests go directly to conversation/memory; reasoning goes to analysis/synthesis.
6. Action requests are planned and then gated by security.
7. Missing parameters route to clarification.
8. Bound tools execute through `ToolRegistry → ToolGateway`.
9. Results are verified and synthesized.
10. Memory and task state are persisted.
11. SSE/REST/voice output returns the final result.

## Agent components

| Component | Path | Actual behavior | Status |
|---|---|---|---|
| Brain | `backend/app/agents/brain.py` | Fast-path decision and main decision policy | Implemented |
| Intent classifier | `backend/app/agents/classifier.py` | Deterministic route first, local model fallback | Implemented |
| Planner | `backend/app/agents/planner.py` | Structured plan with dependency/DAG validation | Implemented |
| Research | `backend/app/agents/research.py` | Web/Wikipedia search and notes | Implemented |
| Coding | `backend/app/agents/coding.py` | Code-oriented node using Ollama/tool context | Partial |
| Desktop/browser/file executors | controller files | Domain-specific plan-step execution | Implemented |
| Universal tool controller | `backend/app/agents/universal_tool_controller.py` | Registry/gateway route for bound tools | Implemented |
| Memory | `backend/app/agents/memory.py` | Context retrieval/storage bridge | Implemented |
| Security | `backend/app/agents/security.py` | Plan-policy gate and authorization field | Implemented |
| Synthesizer | `backend/app/agents/synthesizer.py` | Deterministic summaries or local-model synthesis | Implemented |
| Error recovery | `backend/app/agents/error_recovery.py` | Retry/error state routing | Partial |
| Coordinator | `backend/app/agents/coordinator.py` | Legacy rule/agent coordinator | Partial/compatibility |

## Model routing

The active model is the configured Ollama model (default `llama3.1:8b`). Flash/Pro/Gemini names are compatibility aliases. `get_llm_for_intent` ignores provider/model differences and returns Ollama.

## Tool calling

Each concrete tool extends `BaseTool`, implements validation and execution, and has a risk level. `ToolGateway.assess/execute` applies risk, policy, confirmation, fingerprinting, and approval storage. Bound plans use `ToolRegistry.execute`; approval-bound actions use `execute_approved`.

## Context and memory

Agent state carries messages, plan, structured plan, current step, memory context, security state, tool results, errors, session/task IDs, missing parameters, and request effect/domain. SQL memory and ChromaDB supplement stateful context.

## Error handling and recovery

The graph has:

- `last_error` and bounded retry count.
- hard step cap at 15.
- policy-hold and denial terminal handling.
- no automatic retry of failed side-effecting action.
- clarification for missing parameters.
- task reconciliation for interrupted work at startup.
