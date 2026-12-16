# Fix & Prevention Strategy (Task 29)

## Code Fixes Applied in `fixed_version/fixed_app.py`
1. Added `isinstance(payload, dict)` check returning HTTP `400` on malformed/non-JSON request bodies.
2. Added `isinstance(raw_title, str)` and `.strip()` blank check returning HTTP `400` with `{"error": "Field 'title' must be a non-empty string."}`.
3. Added `VALID_PRIORITIES` validation returning HTTP `400` on unsupported priorities.
4. Added `if task is None:` guard in `GET /tasks/<task_id>` and `PATCH /tasks/<task_id>/complete`, logging `WARNING` and returning HTTP `404`.

## How Regression Is Prevented Going Forward
- Added automated regression tests in `tests/test_fixed_app.py` covering missing `title`, `None` `title`, blank `title`, numeric `title`, non-JSON body, invalid `priority`, and non-existent ID `999`.
- Structured `WARNING` logs alert developers to client `400`/`404` inputs without polluting `ERROR` logs or hiding `500`s.
