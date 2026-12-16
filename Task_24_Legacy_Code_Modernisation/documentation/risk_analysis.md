# Risk Analysis & Mitigation (Task 24)

| Risk Category | Specific Risk During Modernisation | How Risk Was Reduced |
| --- | --- | --- |
| **Behaviour Changes** | Changing `round(..., 2)`, passing score threshold (`50.0`), or dict keys (`"count"`, `"average"`, `"passed"`, `"failed"`, `"students"`) would break downstream callers. | Captured exact outputs in `tests/test_legacy.py` first and asserted exact dictionary equality (`modern == legacy`) in `tests/test_modern.py`. |
| **Incorrect Assumptions** | Assuming malformed rows should raise an exception instead of being skipped like the legacy module did. | Kept skip-on-malformed-row behaviour inside `_parse_student_record()` while replacing bare `except:` with explicit checks. |
| **Compatibility Issues** | Returning `StudentRecord` dataclass objects directly instead of dicts would break callers doing `row["score"]`. | Used `StudentRecord` internally and converted via `.to_dict()` at the module boundary. |
| **Data Handling Problems** | `float(True)` silently becomes `1.0` in Python, and non-string `dept_filter` could crash `.strip()`. | Added `isinstance(raw_score, bool)` rejection and explicit `TypeError` for invalid `dept_filter` types. |
