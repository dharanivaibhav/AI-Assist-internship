# Task 26: Team AI Coding Guidelines and Responsible AI Development Policy

Practical governance framework defining how a small software team uses AI coding tools safely, securely, and transparently.
Covers approved tools, mandatory human code review, security and secrets handling, open-source licence compliance, AI disclosure, and developer feedback templates.

---

## Project Objective
Establish clear, realistic, and beginner-friendly team rules that balance AI-assisted productivity with strict engineering accountability, security, and copyright compliance.

## Policy Sections
- [`guidelines/AI_CODING_POLICY.md`](./guidelines/AI_CODING_POLICY.md) — Core purpose, scope, principles, and prohibited uses.
- [`guidelines/APPROVED_AI_TOOLS.md`](./guidelines/APPROVED_AI_TOOLS.md) — Permitted tools, approved configurations, and allowed/restricted use cases.
- [`guidelines/CODE_REVIEW_CHECKLIST.md`](./guidelines/CODE_REVIEW_CHECKLIST.md) — Practical pre-merge review checklist.
- [`guidelines/SECURITY_AND_SECRETS_POLICY.md`](./guidelines/SECURITY_AND_SECRETS_POLICY.md) — Input validation, parameterized SQL, hashing, `.env` exclusion, and `.env.example` rules.
- [`guidelines/LICENCE_AND_COPYRIGHT_POLICY.md`](./guidelines/LICENCE_AND_COPYRIGHT_POLICY.md) — External licence checks, copyleft boundaries, attribution, and Copilot public-code settings.
- [`guidelines/AI_USAGE_DISCLOSURE.md`](./guidelines/AI_USAGE_DISCLOSURE.md) — Transparent PR disclosure format.
- Examples: [`examples/ACCEPTABLE_AI_USAGE.md`](./examples/ACCEPTABLE_AI_USAGE.md) & [`examples/UNACCEPTABLE_AI_USAGE.md`](./examples/UNACCEPTABLE_AI_USAGE.md)
- Decisions: [`DESIGN_DECISIONS.md`](./DESIGN_DECISIONS.md)

## Tools Covered
GitHub Copilot, Antigravity IDE Agent, approved team-licensed chat assistants, and local/offline coding models (noting privacy opt-out and public-code matching controls).

## Security & Licence Rules Summary
- Never paste secrets or PII into prompts; store keys in environment variables, exclude `.env` via `.gitignore`, and provide `.env.example`.
- Validate inputs server-side, verify dependencies, check licences before copying external snippets, and document third-party attribution.

## How Developers Can Use This Policy
1. Read [`guidelines/AI_CODING_POLICY.md`](./guidelines/AI_CODING_POLICY.md) during onboarding.
2. Run through [`guidelines/CODE_REVIEW_CHECKLIST.md`](./guidelines/CODE_REVIEW_CHECKLIST.md) before opening every Pull Request.
3. Add the disclosure block from [`guidelines/AI_USAGE_DISCLOSURE.md`](./guidelines/AI_USAGE_DISCLOSURE.md) to AI-assisted PRs.
4. Submit policy suggestions via [`feedback/DEVELOPER_FEEDBACK_TEMPLATE.md`](./feedback/DEVELOPER_FEEDBACK_TEMPLATE.md).

## Developer Feedback Status
**Status: Pending** — [`feedback/DEVELOPER_FEEDBACK.md`](./feedback/DEVELOPER_FEEDBACK.md) is currently marked pending until an actual developer completes the template.

## What I Learned
- Effective AI governance focuses on concrete, actionable habits (checking `git diff`, keeping `.env` out of prompts, testing after edits) rather than banning AI altogether.
- Separating security, licensing, and disclosure into focused checklists makes code reviews much faster.

## One Thing I Would Do Differently Next Time
- Pair the written policy with an automated pre-commit hook (e.g., secret scanning and `.env` check) so policy rules are also enforced automatically.
