# Design Decisions (Task 24)

## 1. Preserving Dictionary Return Types at the Public Boundary
- **Choice Made:** Use a frozen `StudentRecord` dataclass internally in `modern_module.py`, while returning standard `dict` objects via `.to_dict()` from `process_student_records()`.
- **Alternative Considered:** Returning `StudentRecord` and `SummaryResult` objects directly to callers.
- **Trade-Off:** Returning plain dicts keeps 100% backwards compatibility with legacy callers and tests, at the small cost of calling `.to_dict()` when building the response.

## 2. Keeping Malformed-Row Skipping Instead of Failing Fast
- **Choice Made:** Keep the legacy behaviour of skipping malformed entries (blank names, non-numeric scores) inside `_parse_student_record()`, while replacing the dangerous bare `except:` with explicit `isinstance` and `(TypeError, ValueError)` checks.
- **Alternative Considered:** Raising a `ValueError` on the first invalid row in `records`.
- **Trade-Off:** Preserves existing batch-processing behaviour without risking unexpected crashes, while still preventing silent swallowing of unrelated bugs (`KeyboardInterrupt`, wrong `dept_filter` type).
