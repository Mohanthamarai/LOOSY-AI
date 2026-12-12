# Reasoning and planning

## Purpose

Describe how request interpretation becomes a structured plan and identify model and deterministic components.

## Model path

The active LLM factory in the audited snapshot resolves to a configured local Ollama model. Compatibility names for cloud providers or model tiers are not evidence of active multi-provider routing. See `backend/app/core/llm.py`, `ollama_provider.py` and `config.py`.

## Planning path

The planner receives the user goal and context, proposes structured actions, checks capability and required parameters, and can use deterministic fallback/decomposition when model planning is unavailable or unsuitable. Graph/controller logic routes the resulting plan. Planning output remains a proposal; tool policy, parameter validation and approval checks govern execution.

## Inputs and outputs

Inputs may include current message, conversation context, available capability schemas and memory/knowledge results. Outputs include direct-response intent, plan steps, dependencies, missing information or a failure/clarification state.

## Evidence and limitations

Source modules show a planning path but do not establish benchmarked reasoning quality, plan correctness rates or latency. Error recovery is not uniform across all tool classes. See [Execution and recovery](execution.md).
