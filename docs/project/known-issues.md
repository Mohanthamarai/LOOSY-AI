# Known issues and limitations

1. The audited current-user path bypasses JWT signature verification and uses a default developer user.
2. Application scope is local-machine oriented; safe remote multi-user operation is not established.
3. Two reported voice integration tests were skipped because STT was unavailable in that test environment.
4. Local hash embeddings have compatibility warnings and do not imply neural semantic quality.
5. Optional voice packages, model assets, microphones and output devices affect functionality.
6. Browser automation can encounter CAPTCHA, MFA and dynamic UI behavior.
7. Desktop control is Windows/application allowlist dependent.
8. Provider status varies with credentials, OAuth and live service reachability.
9. PostgreSQL/Redis production runtime was not verified.
10. App and package version metadata differ in the audited snapshot.

These are evidence-backed limitations from the supplied report, not an exhaustive issue tracker. See [Security](../security/known-vulnerabilities.md) and [Testing](../engineering/testing.md).
