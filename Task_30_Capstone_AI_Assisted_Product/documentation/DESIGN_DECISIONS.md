# Design Decisions (Task 30)

## 1. Server-Rendered Flask + Jinja2 vs. Separate SPA Frontend
- **Choice Made:** Server-rendered Flask templates (`templates/*.html`) enhanced with lightweight progressive JavaScript (`static/js/script.js`).
- **Alternative Considered:** Building a React SPA paired with a separate FastAPI REST backend.
- **Trade-Off:** Server-rendered Flask avoids dual build pipelines, CORS configuration, and JWT token storage complexity—making authentication via `HttpOnly` session cookies simpler and safer for a student capstone, at the cost of full-page reloads on form submissions.

## 2. Parameterized `sqlite3` Queries vs. ORM (SQLAlchemy)
- **Choice Made:** Explicit parameterized `sqlite3` queries inside `models.py` with `contextlib.closing`.
- **Alternative Considered:** Using Flask-SQLAlchemy ORM models and migrations.
- **Trade-Off:** Plain `sqlite3` keeps dependencies minimal (`Flask`, `Werkzeug`, `python-dotenv`, `pytest`), makes every `WHERE user_id = ?` authorization filter transparent to read, and eliminates ORM migration overhead, though migrating to PostgreSQL later would require swapping the SQL connection layer in `models.py`.

## 3. Escaped SQL `LIKE` Search vs. Unescaped Substring Matching
- **Choice Made:** Escape `\`, `%`, and `_` in user search terms with `LIKE ? ESCAPE '\'`.
- **Alternative Considered:** Direct `f"%{query}%"` inside `LIKE ?`.
- **Trade-Off:** Prevents users searching `"100%"` from accidentally matching `"1000"` while keeping SQL query structure simple.
