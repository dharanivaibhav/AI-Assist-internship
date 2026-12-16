# AI Investigation & Verification Notes (Task 29)

## AI Analysis of `incident_logs.log`
When given the two tracebacks from `incident_logs.log`, AI suggested:
1. **[Confirmed]** `payload.get("title")` returned `None` when `"title"` was omitted, causing `.strip()` to raise `AttributeError`. Validate `isinstance(payload, dict)` and `isinstance(raw_title, str)` before calling `.strip()`.
2. **[Confirmed]** `database.get_task_by_id(db_path, 999)` returns `None` when a row does not exist; `buggy_app.py` must check `if task is None:` and return `404`.
3. **[Checked & Rejected as Unnecessary]** AI initially suggested wrapping the SQLite connection in a retry decorator in case `database.py` dropped rows. Inspecting `database.py` proved `get_task_by_id` simply returns `None` cleanly for missing IDs—the bug was purely missing `None` and input validation in the route handler.
