# Approved AI Coding Tools & Permitted Use Cases

## 1. Permitted Tools (Team Baseline)
| Tool Category | Examples | Approved Configuration |
| --- | --- | --- |
| **IDE Assistants** | GitHub Copilot, Antigravity IDE Agent | Public-code matching filter enabled where supported; telemetry/training opt-out verified per team workspace |
| **Chat Assistants** | Approved team-licensed LLM chat | No confidential/secret data in prompts |
| **Local / Offline Models** | Self-hosted or local IDE models | Approved for sanitized local prototyping |

*(Unapproved free browser tools that retain prompts for public model training must not be used with proprietary company code.)*

## 2. Permitted Use Cases
- Drafting boilerplate functions, unit tests, and docstrings—followed by manual verification.
- Explaining unfamiliar APIs, error logs, or SQL queries.
- Brainstorming refactoring steps and edge-case test scenarios.
- Drafting initial `README.md` or changelog summaries verified against real diffs.

## 3. Restricted / Unapproved Use Cases
- Autonomous merging or deploying without human sign-off.
- Sending raw customer PII, `.env` secrets, or private repository dumps to external endpoints.
- Using unverified third-party packages hallucinated by an AI prompt.
