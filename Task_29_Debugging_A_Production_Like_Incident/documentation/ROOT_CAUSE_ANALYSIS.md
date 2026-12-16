# Root Cause Analysis (Task 29)

1. **Root Cause #1 (Missing Payload & Type Validation in `POST /tasks`):**
   `buggy_app.py` line 42 assumed `request.get_json(silent=True)` always returned a dictionary containing a non-null string `"title"`, calling `payload.get("title").strip()` unconditionally. Any missing, `null`, or non-JSON request triggered an unhandled `AttributeError` (`500`).
2. **Root Cause #2 (Missing `None` Check in `GET /tasks/<task_id>`):**
   `buggy_app.py` line 58 assumed `database.get_task_by_id()` always returned a task dictionary and subscripted `task['id']` without checking `if task is None:`, triggering a `TypeError` (`500`) instead of `404 Not Found`.
