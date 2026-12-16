# Task 23: Ship an App With AI Help — Student Task Management Web App

A full-stack Flask and SQLite web application with secure user registration, hashed login sessions, and per-user task CRUD management.
Built with AI assistance, verified via `pytest`, and prepared with `.env.example`, `.gitignore`, and deployment instructions.

---

## Features
- User registration, login, and logout backed by Flask sessions.
- Salted password hashing (`werkzeug.security.generate_password_hash` / `check_password_hash`).
- Per-user task isolation (`add`, `view`, `edit`, `toggle complete`, `delete`) stored in SQLite.
- Server-side validation and friendly flash messages for invalid logins or empty task titles.
- Responsive HTML5/CSS3 interface with delete confirmation dialog.

## Technologies
- **Python 3.14.4**, **Flask 3.1.3**, **Werkzeug 3.1.9**
- **SQLite 3**, **python-dotenv 1.2.4**
- **HTML5 / CSS3 / JavaScript**, **Pytest 9.2.0**

## Folder Structure
```text
Task_23_Ship_An_App_With_AI_Help/
├── app.py
├── models.py
├── requirements.txt
├── .env.example
├── .gitignore
├── templates/ (base, index, register, login, dashboard, edit_task)
├── static/ (style.css, script.js)
├── tests/ (test_auth.py, test_tasks.py)
├── screenshots/README.txt
├── AI_USAGE_LOG.md
├── DESIGN_DECISIONS.md
├── LINKEDIN_POST.md
└── README.md
```

## Installation Instructions
```powershell
cd Task_23_Ship_An_App_With_AI_Help
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
*(Update `FLASK_SECRET_KEY` inside `.env` with a strong random value before running.)*

## Run Commands
```powershell
python -B app.py
```
Then open **`http://127.0.0.1:5023`** in your browser.

## Test Commands
```powershell
python -B -m pytest -p no:cacheprovider -v
```

## Deployment Preparation
> **Honest Status:** This app is **prepared for deployment** locally (not yet deployed to a live cloud URL).

Before deploying to a Linux PaaS (e.g., Render, Railway, or Fly.io):
1. Set environment variables `FLASK_SECRET_KEY` (strong random secret) and `DATABASE_PATH` (on persistent volume).
2. Run with a production WSGI server such as `gunicorn app:app` (Linux) or `waitress-serve --port=8000 app:app` (Windows).
3. Ensure `.env` and `instance/*.db` remain excluded via `.gitignore`.

## Screenshots (Placeholders)
See [`screenshots/README.txt`](./screenshots/README.txt) for screenshot slots (`register_and_login.png`, `dashboard_tasks.png`, `edit_task.png`).

## What I Learned
- Enforcing `AND user_id = ?` in every SQL query and testing cross-user access prevents unauthorized task edits/deletes.
- Properly closing SQLite connections (`contextlib.closing`) avoids file-locking errors on Windows during test cleanup.

## Future Improvements
- Add CSRF token protection (e.g., Flask-WTF) on all POST forms.
- Add task due dates, priority tags, and dashboard filtering.
