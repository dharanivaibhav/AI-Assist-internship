# System Architecture (Task 30)

## Layered Structure
1. **Configuration Layer (`config.py`):** Loads environment variables (`FLASK_SECRET_KEY`, `DATABASE_PATH`, `FLASK_PORT`) safely.
2. **Data & Domain Layer (`models.py`):** Owns SQLite schema initialization, input validation, Werkzeug password hashing, parameterized CRUD/search queries, and productivity summary calculations.
3. **Web Presentation & Routing Layer (`app.py` + `templates/` + `static/`):** Flask routes enforce `@login_required`, call `models.py`, flash feedback, and render responsive Jinja2 HTML templates.

## Main Application Workflows
- **Auth Flow:** `POST /register` or `POST /login` -> `models.create_user` / `authenticate_user` -> `session["user_id"]` set -> redirect `/dashboard`.
- **Dashboard Flow:** `GET /dashboard?status=...&q=...&priority=...` -> `models.list_tasks` + `models.get_productivity_summary` -> render `dashboard.html`.
- **Task Mutation Flow:** `POST /tasks/add`, `/tasks/<id>/edit`, `/tasks/<id>/toggle`, `/tasks/<id>/delete` -> enforce `user_id` ownership -> redirect `/dashboard`.
