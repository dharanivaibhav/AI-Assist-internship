# Incident Timeline (Task 29 — Local Sample Reproduction)

All timestamps below were captured directly from running `python -B incident_reproduction/reproduce_issue.py` and `pytest` locally.

| Time (`2026-12-16`) | Event |
| --- | --- |
| `12:40:11` | Baseline valid request `POST /tasks` (`Verify backup logs`) succeeded (`201 Created`). |
| `12:40:11` | Detection #1: `POST /tasks` with missing `title` (`{'priority': 'high'}`) logged `ERROR` (`AttributeError: 'NoneType' object has no attribute 'strip'`) and returned HTTP `500`. |
| `12:40:11` | Detection #2: `GET /tasks/999` logged `ERROR` (`TypeError: 'NoneType' object is not subscriptable`) and returned HTTP `500`. |
| Post-repro | Analysed `incident_reproduction/incident_logs.log` with AI, verified root causes against `buggy_app.py`, implemented `fixed_version/fixed_app.py`, and confirmed `6 / 6` pytest tests pass. |
