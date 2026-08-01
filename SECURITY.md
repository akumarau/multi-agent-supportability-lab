# Security policy

This repository is an experimental analysis tool, not a security boundary or production diagnostic system.

Report suspected vulnerabilities privately through GitHub Security Advisories after the repository is published. Do not open a public issue containing exploit details, secrets or personal data. Until a maintainer contact is configured, keep reports local and do not test against systems you do not own.

Supported security fixes target the latest release. Never commit API keys; use environment variables or a secret manager. Basic tests require no credentials. See `docs/threat-model.md` for trust boundaries and controls.
