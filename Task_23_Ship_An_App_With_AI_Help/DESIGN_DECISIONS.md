# Design Decisions (Task 23)

## 1. Why Flask Was Selected Instead of Django or FastAPI
- **Choice Made:** Flask `3.1.3` with Jinja2 templates and Flask sessions.
- **Alternatives Considered:**
  - *Django:* Batteries-included ORM, admin panel, and built-in auth, but heavier directory boilerplate for a focused beginner internship web app.
  - *FastAPI:* Excellent for JSON REST APIs, but requires extra setup for server-rendered HTML forms, flash messages, and cookie sessions.
- **Trade-Offs:** Flask keeps routing, session cookies, and HTML rendering transparent and easy to follow while requiring us to write explicit SQLite helper functions and validation in `models.py`.

---

## 2. Why SQLite Was Selected Instead of PostgreSQL or JSON Files
- **Choice Made:** SQLite 3 (via Python standard library `sqlite3`).
- **Alternatives Considered:**
  - *PostgreSQL:* Better for high-concurrency multi-worker production deployments, but requires installing and running an external database server.
  - *JSON file storage:* Simple for single-user scripts, but unsafe under concurrent writes and lacks foreign-key constraints or indexed `WHERE user_id = ?` queries.
- **Trade-Offs:** SQLite needs zero separate server setup, supports relational foreign keys (`users` -> `tasks`), and works out of the box locally; if scaled to multiple server instances later, the data layer in `models.py` would migrate to PostgreSQL.
