# Known vulnerabilities and security gaps

> **Disclosure note:** This is a public documentation repository and this page summarizes source-audit findings. Do not add credentials, private deployment details, or exploit reproductions here. Share further sensitive evidence only through a maintainer-controlled private channel.

## Current-user JWT verification bypass

The supplied source audit identifies an active JWT signature verification bypass in the current-user dependency and a default developer user used by normal dependencies. Token claim decoding without signature validation is not authentication. This is a material limitation.

## Local-only assumption

The application has loopback/local-client boundary checks and startup guards. Remote deployment, reverse proxies or non-loopback binding can invalidate assumptions and are not documented as safe for multi-user use.

## Other unverified areas

- Endpoint-by-endpoint authorization consistency.
- Live biometric false-accept/false-reject and anti-spoof performance.
- Secret rotation and protected backup/support-bundle guarantees.
- Complete redaction of logs and exported diagnostics.
- Effective rate-limit coverage.
- External provider OAuth/token security in a deployed environment.

## Status

These are source-review findings from the supplied audit, not an external penetration test. Resolve authentication and authorization gaps before presenting the application as production-ready. Refer to the roadmap’s release-hardening and privacy milestones.
