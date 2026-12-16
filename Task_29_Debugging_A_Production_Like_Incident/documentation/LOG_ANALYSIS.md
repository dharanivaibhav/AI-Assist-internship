# Structured Log Analysis (Task 29)

Relevant excerpts from [`incident_reproduction/incident_logs.log`](../incident_reproduction/incident_logs.log):

```text
2026-12-16 12:40:11 | INFO | incident.buggy_app | POST /tasks received payload={'priority': 'high'}
2026-12-16 12:40:11 | ERROR | incident.buggy_app | Unhandled error in POST /tasks: 'NoneType' object has no attribute 'strip'
Traceback (most recent call last):
  File ".../incident_reproduction/buggy_app.py", line 42, in create_task
    title = payload.get("title").strip()
AttributeError: 'NoneType' object has no attribute 'strip'
2026-12-16 12:40:11 | INFO | incident.buggy_app | GET /tasks/999 requested
2026-12-16 12:40:11 | ERROR | incident.buggy_app | Unhandled error in GET /tasks/999: 'NoneType' object is not subscriptable
Traceback (most recent call last):
  File ".../incident_reproduction/buggy_app.py", line 58, in get_task
    summary = f"#{task['id']}: {task['title']}"
TypeError: 'NoneType' object is not subscriptable
```

## Key Observations from Logs
1. Structured timestamps and log levels (`INFO` vs. `ERROR`) pinpointed the exact incoming request payload (`{'priority': 'high'}`) and exact failing line numbers (`buggy_app.py:42` and `buggy_app.py:58`).
2. Both failures were unhandled `NoneType` assumptions—not database outages or SQLite connection failures.
