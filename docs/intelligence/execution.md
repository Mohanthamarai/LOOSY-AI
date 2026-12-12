# Execution and error recovery

## Purpose

Explain the boundary between a proposed plan and a side effect.

## Tool execution

Agent/controller code resolves a named capability through `backend/app/tools/registry.py`. The registry routes calls into `backend/app/tools/gateway.py`; the gateway assesses tool and parameter risk, applies policy, and can require a user approval. The approval service stores an action-bound decision and the audited path rechecks/claims approval before execution. Tools return structured results or errors.

## Error outcomes

| Failure | Documented handling |
|---|---|
| Missing required input | Clarify before running the capability |
| Unknown/unsupported capability | Reject or return a bounded planner/controller error |
| Policy blocks operation | Return a denial; no successful tool result should be claimed |
| Approval denied/expired/cancelled | Stop the associated action path |
| Tool service error | Return failure details to the task/agent path; retry support is selective |
| Verification mismatch | Verification modules exist, but coverage varies by capability |

## Limits

The presence of an error-recovery module does not mean all failures trigger autonomous replanning. The source research identifies recovery depth as partial/uncertain. A tool result is only as reliable as the underlying service response and verification wired for that tool.
