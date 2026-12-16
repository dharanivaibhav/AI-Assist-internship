# AI Usage & Verification Log (Task 23)

## 1. Parts Generated or Assisted by AI
- Initial Flask application factory structure (`app.py`), Jinja2 templates (`templates/`), and responsive CSS (`static/style.css`).
- SQLite schema and CRUD helper scaffolding in `models.py`.
- Initial `pytest` fixture structure in `tests/test_auth.py` and `tests/test_tasks.py`.

## 2. Parts Reviewed Manually
- Every SQL query in `models.py` to confirm `?` parameterized placeholders and `AND user_id = ?` ownership checks.
- Session handling (`session.clear()` before setting `user_id` on login/register) and secret management (`os.environ.get("FLASK_SECRET_KEY")` with `.gitignore` excluding `.env`).
- Windows SQLite connection closing (`contextlib.closing`).

## 3. Mistakes Discovered & Corrections Made
1. **Windows SQLite File Lock:** Initial `with sqlite3.connect(db_path) as conn:` patterns commit transactions without closing the file handle, causing Windows `PermissionError` when cleaning temporary test databases. **Fix:** Wrapped every connection in `contextlib.closing(sqlite3.connect(db_path))`.
2. **Missing Cross-User Authorization Check on `edit_task`:** Ensuring `get_task_for_user`, `update_task_for_user`, `toggle_task_for_user`, and `delete_task_for_user` ALL filter by `WHERE id = ? AND user_id = ?` prevents Insecure Direct Object Reference (IDOR) bugs.
3. **Blank Task Title Validation:** Added explicit server-side `title.strip()` validation so whitespace-only submissions return `400` with a flash error message.

## 4. How the Code Was Tested
- Executed `python -B -m pytest -p no:cacheprovider -v` covering `tests/test_auth.py` and `tests/test_tasks.py`.
- Started `app.py` locally and verified HTTP responses (`GET /`, `GET /login`, `GET /register`, unauthenticated redirect on `GET /dashboard`).
- **Deployment Status:** Deployment preparation files (`.env.example`, `.gitignore`, `requirements.txt`, `create_app` factory) are ready, **not** deployed to a live cloud host yet.
