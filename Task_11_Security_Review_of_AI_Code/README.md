# Task 11: Security Review of AI Code

## Project Overview
This project demonstrates how to review AI-generated Python backend code for common security vulnerabilities and fix them cleanly. It pairs an intentionally insecure educational login prototype with a hardened Flask + SQLite implementation and automated security tests.

## Objective
Identify, explain, and remediate three critical security issues commonly found in unreviewed AI-generated login backends:
1. SQL injection vulnerabilities.
2. Plain-text password storage.
3. Missing server-side input validation.

## Technologies Used
- **Python 3**
- **Flask 3.1.3** (`requirements.txt`)
- **Werkzeug 3.1.9** (`generate_password_hash`, `check_password_hash`)
- **SQLite 3** (Python standard library)
- **unittest** (Python standard library)

## Security Issues Identified
In [`insecure_login.py`](./insecure_login.py) *(educational demonstration only)*:
1. **SQL Injection:** User inputs are interpolated into raw SQL via an f-string.
2. **Plain-Text Passwords:** Passwords are saved and matched directly without hashing.
3. **Missing Input Validation:** No type, character, blank-value, or length validation is performed on incoming JSON payloads.

## Security Improvements
In [`secure_login.py`](./secure_login.py):
1. **Parameterized SQL Queries:** Every `sqlite3` statement uses `?` placeholders.
2. **Salted Password Hashing:** Passwords are hashed using `generate_password_hash()` and verified via `check_password_hash()`.
3. **Server-Side Validation & Safe Errors:** `validate_username()` and `validate_password()` reject invalid payloads with `400 Bad Request`, while failed logins return a generic `401 Invalid username or password.` response without logging or exposing passwords.
4. **Fictional Sample Accounts Only:** Uses demo accounts (`demo_student`, `lab_learner`) with sample passwords for testing.

See [`security_review.md`](./security_review.md) for the side-by-side comparison table and [`security_checklist.md`](./security_checklist.md) for a reusable review checklist.

## Installation Instructions
```powershell
cd Task_11_Security_Review_of_AI_Code
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Execution Instructions
Run the corrected secure login server locally on `http://127.0.0.1:5012`:
```powershell
python -B secure_login.py
```
*(Note: [`insecure_login.py`](./insecure_login.py) is labeled educational-only and should not be deployed.)*

## Testing Instructions
Run all unit and security tests from inside `Task_11_Security_Review_of_AI_Code`:
```powershell
python -B -m unittest discover -s tests -v
```
All 5 test cases in [`tests/test_secure_login.py`](./tests/test_secure_login.py) verify valid login, hashed password storage in SQLite, `401` authentication failures, SQL-injection blocking, and `400` invalid-input handling.

## What I Learned
- AI-generated prototypes often prioritize "working fast" over security and may emit string-interpolated SQL or plain-text passwords unless explicitly reviewed.
- Parameterized SQL queries completely eliminate classic SQL injection in SQLite without complex string escaping.
- Server-side validation and generic `401` responses protect both application stability and user privacy.
