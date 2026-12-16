# Task 29: Production-Like Incident Investigation and Post-Incident Report

A local Flask + SQLite Task Management API featuring a controlled, harmless incident reproduction, structured logging, AI-assisted log investigation, fix verification, and a formal post-incident report.

---

## Project Objective
Practice real-world incident debugging end-to-end: reproduce an error cleanly, capture structured logs, diagnose root causes with AI (verifying against code), ship the fix, and prevent regressions with automated tests.

## Application Overview
- [`incident_reproduction/buggy_app.py`](./incident_reproduction/buggy_app.py) — Baseline app with controlled `500` bugs on missing `title` and missing `task_id`.
- [`incident_reproduction/reproduce_issue.py`](./incident_reproduction/reproduce_issue.py) — Automated reproduction script writing [`incident_reproduction/incident_logs.log`](./incident_reproduction/incident_logs.log).
- [`fixed_version/fixed_app.py`](./fixed_version/fixed_app.py) & [`app.py`](./app.py) — Fixed API returning clean `400` and `404` JSON responses.

## How to Reproduce the Issue & Inspect Logs
```powershell
cd Task_29_Debugging_A_Production_Like_Incident
python -B incident_reproduction/reproduce_issue.py
Get-Content incident_reproduction/incident_logs.log
```

## Root Cause, Fix & How AI Helped
- **Root Cause:** Unchecked `None` dereferences on `payload.get("title").strip()` and `task['id']` when `task` is `None`.
- **AI Debugging:** AI identified both `NoneType` bugs from `incident_logs.log`, while a redundant DB-retry suggestion was rejected after inspecting `database.py`.
- **Fix:** Added JSON/type/blank validation (`400`) and `if task is None:` guards (`404`) in `fixed_version/fixed_app.py`.

## How to Run Tests & Post-Incident Report
```powershell
python -B -m pytest -p no:cacheprovider -v
```
Observed result: **6 / 6 tests passed** (`2` reproduction + `4` regression tests).  
Read the full report in [`documentation/POST_INCIDENT_REPORT.md`](./documentation/POST_INCIDENT_REPORT.md).

## What I Learned
- Structured logs with timestamps and exception tracebacks cut debugging time dramatically.
- Separating `400`/`404` client errors (`WARNING`) from unexpected crashes (`ERROR`) keeps incident monitoring clean.

## One Thing I Would Do Differently Next Time
- Add a global Flask `@app.errorhandler(Exception)` fallback returning structured JSON `500` errors on any unexpected route failure.
