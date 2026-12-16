# Post-Incident Report (Task 29)

## 1. Incident Summary
A controlled, harmless bug in the sample Task Management Flask API (`buggy_app.py`) caused `POST /tasks` (when omitting `title`) and `GET /tasks/999` (when requesting a non-existent task ID) to crash with HTTP `500 Internal Server Error` instead of returning `400` and `404` responses.

## 2. Impact in the Sample Application
- Clients sending incomplete JSON payloads or querying deleted/non-existent IDs received generic `500` errors instead of actionable `400`/`404` JSON error messages.
- No real user data or external systems were affected (isolated local sample SQLite DB only).

## 3. Timeline
See [`INCIDENT_TIMELINE.md`](./INCIDENT_TIMELINE.md) — incident reproduced and logged at `2026-12-16 12:40:11`, root causes confirmed, fix implemented, and all 6 pytest cases passed.

## 4. Detection Method
Detected via `incident_reproduction/reproduce_issue.py`, `tests/test_bug_reproduction.py`, and `ERROR` stack traces in `incident_reproduction/incident_logs.log`.

## 5. Relevant Logs
Captured `AttributeError` at `buggy_app.py:42` and `TypeError` at `buggy_app.py:58` — see [`LOG_ANALYSIS.md`](./LOG_ANALYSIS.md).

## 6. AI Investigation Suggestions
AI accurately pinpointed the missing `None`/type guards on `payload.get("title")` and `get_task_by_id()`, while an unnecessary DB-retry suggestion was rejected after reading `database.py` (see [`AI_INVESTIGATION.md`](./AI_INVESTIGATION.md)).

## 7. Actual Root Cause
Unchecked `None` dereferences on unvalidated request JSON (`POST /tasks`) and missing task lookups (`GET /tasks/<task_id>`).

## 8. Resolution and Fix
Implemented strict input validation (`400`) and `None` checks (`404`) in `fixed_version/fixed_app.py` (exposed via `app.py`).

## 9. Regression Test Results
Executed `python -B -m pytest -p no:cacheprovider -v`:
- `tests/test_bug_reproduction.py`: **2 / 2 passed** (confirms controlled failure on `buggy_app.py`)
- `tests/test_fixed_app.py`: **4 / 4 passed** (confirms `201`, `200`, `400`, and `404` on `fixed_app.py`)
- **Total:** **6 / 6 passed** in `0.46s`.

## 10. Prevention Steps
Enforced server-side type/blank checks, added `test_fixed_app.py` regression suite, and logged client validation errors at `WARNING` level.

## 11. Lessons Learned
- Structured logs with timestamps and tracebacks turn mysterious `500` failures into seconds-long root-cause investigations.
- Never assume optional dictionary lookups (`.get(...)` or DB queries) return non-`None` values.
