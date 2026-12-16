# AI Usage Disclosure Guidelines

## Why Disclose AI Assistance?
Transparent disclosure builds trust during code reviews, helps reviewers focus extra attention on edge cases or licensing checks, and complies with open-source or organizational transparency norms.

## When Disclosure Is Required
- Any Pull Request where substantial implementation code, tests, or documentation were drafted with an AI coding assistant.
- External open-source contributions where the target repository requests AI disclosure in `CONTRIBUTING.md` or PR templates.

## How to Credit / Disclose AI Use in Pull Requests
Add a brief, factual note in the PR description (never claim AI ran tests or reviewed code that only you verified):

```markdown
### AI Assistance Disclosure
- **Tool Used:** [e.g., Antigravity / GitHub Copilot]
- **Scope Assisted:** [e.g., Drafted initial pytest fixtures and README outline]
- **Human Verification:** [e.g., Manually reviewed all SQL queries, fixed bool validation bug, and ran pytest (12/12 passed)]
```
