# Security Policy

## Supported versions

| Version | Supported |
| --- | --- |
| Latest on `main` | Yes |
| Older releases | Best effort |

## Reporting a vulnerability

**Do not open public issues for security vulnerabilities.**

If you discover a security issue:

1. Email the maintainer privately (configure your contact in GitHub repo settings)
2. Or use [GitHub Private Vulnerability Reporting](https://docs.github.com/en/code-security/security-advisories/guidance-on-reporting-and-writing-information-about-vulnerabilities/privately-reporting-a-security-vulnerability) if enabled

Include:

- Description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

We aim to respond within 72 hours.

## Security design principles

DARIOS AI is built with privacy and safety in mind:

### Local Privacy Bubble

When privacy mode is active:

- Processing stays on the local machine
- No data is sent to external services without explicit user consent
- The UI clearly indicates: **Privacy Mode: Local · Internet: Off · Data leaves PC: No**

### Risk Lighthouse

Before executing potentially dangerous actions (shell scripts, file deletion, network calls to external APIs), the assistant:

1. Analyzes the command or action
2. Displays risk level and explanation
3. Requires user confirmation for high-risk operations

### Sensitive data

- Do not commit secrets, API tokens, or `.env` files
- Local memory and uploads stay in ignored directories (`uploads/`, `memory/`, `fog-memory/`)
- Use `.env.example` for configuration templates only

### Dependencies

- Dependabot monitors dependencies weekly
- Critical security updates should be merged promptly

## Scope

This policy covers:

- DARIOS AI desktop application
- FastAPI backend
- Docker service configuration
- GitHub Actions CI workflows

Third-party services (Ollama, Docker Hub, etc.) follow their own security policies.
