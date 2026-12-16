# Task 30: Capstone — Student Productivity Planner

A full-stack **Student Productivity Planner** web application built with Python, Flask, SQLite, HTML5, CSS3, and JavaScript using responsible AI-assisted engineering.
Includes secure hashed authentication, priorities, due dates, search/filtering, productivity metrics, automated `pytest` coverage, deployment prep, and a demo video plan.

---

## Project Objective, Problem Statement & Target Users
- **Objective:** Deliver a polished, client-ready student planner web product with upfront requirements/architecture, clean modular code, security controls, tests, and transparent AI documentation.
- **Problem Statement & Target Users:** Students juggling multiple courses need a clean, private planner to prioritize assignments, track due dates, and monitor completion progress without bloated tools.

## Main Features
- Landing page, registration, login, and logout with Flask cookie sessions & Werkzeug salted password hashing.
- Task CRUD (`create`, `view`, `edit`, `toggle completion`, `delete`) with `low`/`medium`/`high` priorities and `YYYY-MM-DD` due dates.
- Dashboard search (`title` & `description`) and filtering (`status`, `priority`) plus 5 live productivity summary cards.
- Strict server-side validation and per-user data isolation (`WHERE user_id = ?`).

## Technologies Used
- **Backend:** Python `3.14.4`, Flask `3.1.3`, Werkzeug `3.1.9`, `python-dotenv 1.2.4`, SQLite 3
- **Frontend:** HTML5 (Jinja2), CSS3, JavaScript
- **Testing:** Pytest `9.2.0`

## Architecture & Database Overview
- Layered architecture (`config.py` -> `models.py` -> `app.py` + `templates/` + `static/`) documented in [`documentation/SYSTEM_ARCHITECTURE.md`](./documentation/SYSTEM_ARCHITECTURE.md).
- Relational SQLite schema (`users` 1:N `tasks` with foreign keys) documented in [`documentation/DATABASE_DESIGN.md`](./documentation/DATABASE_DESIGN.md).
- Requirements & design docs: [`REQUIREMENTS.md`](./documentation/REQUIREMENTS.md), [`USER_STORIES.md`](./documentation/USER_STORIES.md), [`ACCEPTANCE_CRITERIA.md`](./documentation/ACCEPTANCE_CRITERIA.md), [`DESIGN_DECISIONS.md`](./documentation/DESIGN_DECISIONS.md).

## Installation & Environment Setup
```powershell
cd Task_30_Capstone_AI_Assisted_Product
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```
*(Set a strong random `FLASK_SECRET_KEY` in `.env` before running.)*

## Run & Test Commands
```powershell
# Run automated pytest suite (auth, tasks, dashboard)
python -B -m pytest -p no:cacheprovider -v

# Start local planner app at http://127.0.0.1:5030
python -B app.py
```

## Screenshots, Deployment & Demo Video
- **Screenshots (Placeholders):** [`screenshots/README.txt`](./screenshots/README.txt)
- **Deployment Instructions & Status:** [`documentation/DEPLOYMENT_GUIDE.md`](./documentation/DEPLOYMENT_GUIDE.md) — **Live URL: `[Pending deployment]`**
- **Demo Video Plan & Status:** [`documentation/DEMO_VIDEO.md`](./documentation/DEMO_VIDEO.md) — **Demo Video Link: `[Pending recording]`**

## Responsible AI Usage
Full transparency log covering AI-assisted vs. manual work, code review checks, SQL wildcard bug fix, licences, and secrets protection: [`documentation/AI_USAGE_AND_RESPONSIBILITY.md`](./documentation/AI_USAGE_AND_RESPONSIBILITY.md).

## What I Learned
- Writing requirements, user stories, acceptance criteria, and database schemas before coding keeps a multi-feature capstone cohesive.
- Testing authentication, cross-user isolation (`404`), and subtle SQL `LIKE` escaping early catches security and correctness gaps before release.

## Future Improvements
- Add CSRF token protection (Flask-WTF) and automated upcoming-deadline reminders.
- Deploy to a persistent cloud host and record the walkthrough video.
