# Security Checklist for Reviewing AI-Generated Code

Use this checklist before accepting any AI-generated backend or database code:

- [ ] **Parameterized Queries Only:** Are all SQL queries using placeholders (`?`, `%s`, or ORM bindings) instead of f-strings, `+`, or `.format()`?
- [ ] **No Plain-Text Passwords:** Are passwords hashed with a salted cryptographic helper (e.g., `werkzeug.security.generate_password_hash`, `bcrypt`, or `argon2`) and compared with constant-time verification?
- [ ] **Server-Side Input Validation:** Does the server validate data types, required fields, allowed characters, and min/max lengths for every input?
- [ ] **Safe Error Handling:** Do errors return safe HTTP status codes (`400` / `401` / `404`) without stack traces, SQL queries, or user-enumeration hints?
- [ ] **No Logged or Returned Secrets:** Does the code avoid printing, logging, or returning passwords, password hashes, API keys, or private tokens?
- [ ] **No Hardcoded Real Credentials:** Are only clearly labeled fictional/sample values used in demos and tests?
- [ ] **Debug Mode Disabled:** Is `debug=False` set when starting Flask/web apps outside local interactive debugging?
- [ ] **Security Tests Written & Executed:** Are valid inputs, invalid inputs, authentication failures, and SQL-injection payloads covered by automated tests?
