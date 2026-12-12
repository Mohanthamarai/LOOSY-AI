# Risk and approval controls

## Purpose

Describe how the application documents risk-sensitive tool execution.

## Controls

The audited gateway evaluates requested tools and parameters, applies policy, and can route sensitive/consequential calls to an approval service. The approval record is described as fingerprint-bound, expiring and consumed once, with revalidation before dispatch. Separate filesystem/browser/desktop policies provide narrower operation checks.

## What this does not guarantee

- Every API route invokes the same gate.
- Approval confirms the user is authenticated.
- Local process compromise is prevented.
- An allowed action is harmless or reversible.
- The implementation has undergone security review.

## Review guidance

When adding a tool, trace its registration, gateway invocation, risk classification, parameter validation, approval behavior, execution result and audit event. Test denial, expiry, replay and changed parameters in the source project.
