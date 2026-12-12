# Security and privacy notes

This repository publishes technical documentation only. Do not add application code, `.env` files, credentials, tokens, local databases, user data, audio recordings, voiceprints, support bundles or machine-specific logs.

## Application security status

The inspected application snapshot is local-machine oriented. Its source audit records a current-user path where JWT signature verification is bypassed and a fixed development user is used. Policy checks, approval records, encryption helpers, security headers and audit models do not mean the application has passed an independent security review.

Tool approvals are documented as action-bound and subject to revalidation in the audited gateway path. This is a source claim about the inspected snapshot; it is not a guarantee that every API route or integration has equivalent controls. Voice identity components do not establish biometric accuracy or anti-spoof protection.

When updating these pages, re-check source and avoid publishing secrets or personal data from logs, configuration, database files, audio samples or support bundles. Report suspected vulnerabilities privately to the repository owner rather than publishing exploit details.
