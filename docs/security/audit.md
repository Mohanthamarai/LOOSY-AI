# Audit logging

## Purpose

Summarize the observed operational/audit surfaces and their limits.

## Source surfaces

The source includes request logging, audit-log model records and redaction utilities. Relevant references include `backend/app/main.py`, `backend/app/models/` audit models and security/logging helpers under `backend/app/core/` and `backend/app/security/`.

## Data handling

Logs and audit records may reveal user activity, paths, provider metadata or errors. Redaction helpers are not proof that every field or exception is safe. The audit identifies decoded JWT subject logging without signature verification; such a subject must not be treated as an authenticated identity.

## Retention and export

The supplied research does not establish a complete retention policy, tamper-evident storage, centralized export or independent review. Keep local logs/support bundles private and inspect/redact them before sharing.
