# AI-Generated Code Review Checklist

Every developer must verify these items before marking a Pull Request ready for review:

## 1. Comprehension & Design
- [ ] I can explain every function, condition, and side effect in my diff.
- [ ] The code follows project structure, naming conventions, and `AGENTS.md` / style rules.
- [ ] No unnecessary third-party libraries or over-engineered abstractions were added.

## 2. Testing & Verification
- [ ] Automated tests cover valid inputs, boundary cases, and invalid-input errors.
- [ ] All tests were executed *after* the final edit and observed passing.
- [ ] Documentation (`README.md`, `.env.example`) matches actual commands and behaviour.

## 3. Security & Secrets
- [ ] All user inputs are validated server-side; SQL queries use parameterized placeholders (`?`).
- [ ] Passwords use salted cryptographic hashing; no secrets or `.env` files are committed.
- [ ] Error responses do not leak stack traces, passwords, or internal paths.

## 4. Licensing & Attribution
- [ ] External code or dependencies have compatible licences and proper attribution.
- [ ] Public-code matching warnings (e.g., Copilot code references) were checked and resolved.

## 5. Human Approval
- [ ] Important architectural, security, or database schema changes have explicit human teammate approval before merge.
