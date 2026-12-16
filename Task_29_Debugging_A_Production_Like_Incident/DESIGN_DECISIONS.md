# Design Decisions (Task 29)

## 1. Reproducing the Incident in an Isolated Local Sample App
- **Choice Made:** Keep `buggy_app.py` and `reproduce_issue.py` inside `incident_reproduction/` using a temporary SQLite database.
- **Alternative Considered:** Introducing faults into an earlier shared task folder or running against persistent data.
- **Trade-Off:** Keeping a self-contained reproduction folder takes a few extra files, **but** it guarantees earlier tasks stay untouched, avoids corrupting real data, and lets anyone re-run the exact reproduction script safely.

## 2. Adding Automated Regression Tests After Fixing the Bug
- **Choice Made:** Keep both `tests/test_bug_reproduction.py` (proving the bug) and `tests/test_fixed_app.py` (verifying `400`/`404` fixes).
- **Alternative Considered:** Manual one-off `curl` checks after patching `fixed_app.py`.
- **Trade-Off:** Writing regression tests adds a bit of upfront effort, **but** it ensures future edits never reintroduce the same `500` crash on missing fields or unknown IDs.
