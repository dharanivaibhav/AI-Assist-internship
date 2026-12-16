# Team AI Coding Policy (Task 26)

## 1. Purpose
This policy establishes clear, practical guardrails for using AI coding assistants within a small software development team. Its goal is to capture productivity benefits while protecting code quality, security, licensing compliance, and developer accountability.

## 2. Scope
Applies to all team members (full-time engineers, interns, and contractors) writing application code, tests, SQL queries, infrastructure scripts, or documentation across team repositories.

## 3. Core Principles
1. **Human Accountability:** The developer opening a Pull Request is responsible for every line submitted—not the AI tool.
2. **Understand Before Accepting:** Never paste or merge AI-generated code that you cannot explain line-by-line.
3. **Mandatory Review & Testing:** All AI-assisted changes must pass automated tests (`pytest` / `unittest`) and human code review before merging to `main`.
4. **Zero Secrets in Prompts:** Never paste passwords, API keys, `.env` files, customer data, or proprietary secrets into unapproved AI tools.
5. **Respect Licences & Attribution:** Verify that generated snippets do not introduce incompatible open-source licences or unattributed third-party code.

## 4. Prohibited Uses
- Merging unreviewed or untested AI-generated code directly into `main`.
- Pasting production secrets, personal user data, or private credentials into AI chat prompts.
- Copying large third-party code blocks matched to unknown or incompatible licences.
- Misrepresenting AI-generated tests or outputs as verified without executing them.

## 5. Related Policy Documents
- [`APPROVED_AI_TOOLS.md`](./APPROVED_AI_TOOLS.md)
- [`CODE_REVIEW_CHECKLIST.md`](./CODE_REVIEW_CHECKLIST.md)
- [`SECURITY_AND_SECRETS_POLICY.md`](./SECURITY_AND_SECRETS_POLICY.md)
- [`LICENCE_AND_COPYRIGHT_POLICY.md`](./LICENCE_AND_COPYRIGHT_POLICY.md)
- [`AI_USAGE_DISCLOSURE.md`](./AI_USAGE_DISCLOSURE.md)
