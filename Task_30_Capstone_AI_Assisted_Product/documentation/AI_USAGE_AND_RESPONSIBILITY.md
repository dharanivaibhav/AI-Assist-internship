# Responsible AI Usage & Accountability Log (Task 30)

## 1. AI-Assisted vs. Manual Work
- **AI-Assisted:** Initial Flask application structure, Jinja2 template scaffolding, CSS grid layout, and initial test suite drafts.
- **Manual / Human-Controlled:** Requirements & architecture docs written before implementation, security review of every SQL query and session flow, verification of edge cases (`100%` literal `LIKE` escaping, `YYYY-MM-DD` date validation), and final testing.

## 2. How Generated Code Was Reviewed & Verified
- Checked every SQLite query in `models.py` for `?` parameterized placeholders and `WHERE user_id = ?` authorization filters.
- Tested registration, invalid logins, due-date format checks, blank titles, cross-user isolation (`404`), search wildcard escaping, and summary calculations via `pytest`.

## 3. AI Mistakes Discovered & Fixed
1. **SQL `LIKE` Wildcard Leakage:** Initial search query used `LIKE ?` without `ESCAPE '\'`, causing `"100%"` to match `"1000"`. Fixed with explicit escaping and verified in `test_dashboard.py`.
2. **Unclosed Windows SQLite Connections:** Ensured all `sqlite3.connect(...)` calls use `contextlib.closing`.

## 4. Licences, External Sources & Secrets Protection
- Uses standard OSI-approved Python packages (`Flask`, `Werkzeug`, `python-dotenv`, `pytest` — BSD-3-Clause / MIT).
- `.env` and `*.db` files are excluded via `.gitignore`; `.env.example` holds placeholder names only.
