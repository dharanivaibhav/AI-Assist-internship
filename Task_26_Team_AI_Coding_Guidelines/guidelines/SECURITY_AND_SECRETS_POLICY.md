# Security & Secrets Handling Policy

## 1. Security Verification for AI-Generated Code
1. **Input Validation:** Validate type, length, format, and allowed values on the server side for every endpoint or CLI input.
2. **Database Safety:** Use parameterized SQL queries (`?` placeholders or ORM bindings) everywhere—never f-strings or string concatenation in SQL.
3. **Authentication Hygiene:** Hash passwords with strong salted algorithms (e.g., `werkzeug.security.generate_password_hash`, `argon2`, `bcrypt`). Never log or return passwords or hashes.
4. **Dependency Review:** Confirm every AI-suggested package in `requirements.txt` or `package.json` is real (not typosquatted/hallucinated), actively maintained, and vulnerability-checked.
5. **Security Checks:** Run security linters/tests (including SQLi, invalid input, and cross-user authorization checks) before merging.

## 2. Secrets Handling Rules
- **Environment Variables Only:** Store API keys, Flask `SECRET_KEY`, and database credentials in environment variables or a managed secret store.
- **Never Commit `.env`:** Include `.env` in `.gitignore` before creating local config files.
- **Provide `.env.example`:** Commit a `.env.example` template containing placeholder keys (`API_KEY=your-key-here`), never real credentials.
- **Sanitize AI Prompts:** Replace real URLs, tokens, or emails with synthetic placeholders (`demo_user`, `127.0.0.1`) before asking an AI tool for help.
