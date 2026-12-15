# Security Review: Insecure vs. Secure Login Backend (Task 11)

This review compares the intentionally insecure AI-generated login prototype ([`insecure_login.py`](./insecure_login.py)) against the hardened implementation ([`secure_login.py`](./secure_login.py)).

---

## Security Comparison Table

| Security Issue | Insecure Implementation | Secure Implementation | Explanation |
| --- | --- | --- | --- |
| **SQL Injection** | Builds SQL with an f-string: `f"... WHERE username = '{username}' ..."` | Uses parameterized queries: `conn.execute("SELECT username, password_hash FROM users WHERE username = ?", (clean_username,))` | String interpolation lets attackers inject SQL syntax (such as `' OR '1'='1`) to bypass authentication or read/modify database records. Parameterized placeholders keep data strictly separated from SQL commands. |
| **Plain-Text Password Storage** | Inserts and compares raw passwords directly (`password TEXT`) | Hashes passwords with `werkzeug.security.generate_password_hash()` and verifies via `check_password_hash()` | If a database file or backup is leaked, plain-text passwords immediately expose every user's account (and any reused passwords elsewhere). Salted cryptographic hashes prevent plaintext recovery. |
| **Missing Input Validation** | Reads `data.get("username", "")` with no type, length, or character checks | Enforces server-side `validate_username()` and `validate_password()` returning HTTP `400` on invalid input | Unvalidated inputs allow blank credentials, wrong data types, oversized payloads, and unexpected exceptions. Server-side validation enforces strict rules even if client validation is bypassed. |
| **User Enumeration & Error Leakage** | Returns unstructured failures or overly specific cues | Returns a uniform `401` message (`"Invalid username or password."`) and never logs or echoes passwords | Generic error messages prevent attackers from discovering which usernames exist in the database. |

---

## Detailed Explanations

### 1. SQL Injection
- **Why it is dangerous:** When user-supplied strings are concatenated directly into an SQL statement, SQLite interprets special characters (`'`, `--`, `OR`, `UNION`) as executable SQL code. An attacker entering `' OR '1'='1` in the insecure version can make the `WHERE` clause always evaluate to true and log in without knowing a valid password.
- **How it was fixed:** All database operations in `secure_login.py` pass tuple parameters (`?`) to `sqlite3`. SQLite treats parameter values strictly as literal data, never as SQL syntax.

### 2. Password Hashing
- **Why it is dangerous:** Storing passwords in plain text means anyone with read access to `users.db` (via SQL injection, backups, or file leaks) immediately sees every user's password.
- **How it was fixed:** `secure_login.py` uses Werkzeug's `generate_password_hash()` (which automatically generates a random salt and uses a strong key-derivation function) before saving `password_hash`, and checks logins with `check_password_hash()`. Passwords are never logged or returned in API responses.

### 3. Input Validation
- **Why it is dangerous:** Relying on frontend forms or trusting raw JSON leads to crashes, empty accounts, unexpected types (like integers or `null`), or excessively long strings.
- **How it was fixed:** `validate_username()` checks type, strips whitespace, and enforces `^[A-Za-z0-9_]{3,30}$`. `validate_password()` checks type, rejects blank strings, and enforces `8–128` characters. Invalid requests fail early with HTTP `400 Bad Request`.
