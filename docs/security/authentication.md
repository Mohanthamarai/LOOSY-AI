# Authentication and permissions

## Purpose

Clarify the difference between local request-boundary checks, application identity and tool authorization.

## Current-user path

The source audit records JWT as a dependency but reports signature verification bypassed in the current-user path, with a default development user used by normal dependencies. A logger that decodes token claims without verifying a signature is not authentication. Endpoint-level authorization must be checked individually.

## Local boundary

Middleware/startup logic limits intended use to loopback/local clients. This is a single-machine trust boundary and does not provide robust multi-user identity or safe proxy-based remote access.

## Tool permissions

ToolGateway risk/policy and approval services constrain selected side effects. They do not replace request authentication. CORS and security headers are not authorization mechanisms.

## Status and action

Production authentication is planned/not verified in the supplied research. Re-enable signature validation, remove fixed-user defaults, define authorization scopes and add tests before claiming authenticated multi-user operation.
