# Behaviour Comparison: Legacy vs. Modernised Module (Task 24)

| Scenario | `legacy_module.py` | `modern_module.py` | Preserved? |
| --- | --- | --- | --- |
| Process valid + malformed mixed records | `count=3, average=67.67, passed=2, failed=1` | `count=3, average=67.67, passed=2, failed=1` | Yes (exact match) |
| Case-insensitive department filter (`"cs"`) | `count=2, average=63.5` | `count=2, average=63.5` | Yes (exact match) |
| Empty list `[]` or `None` input | Returns empty summary (`count=0`) | Returns empty summary (`count=0`) | Yes (exact match) |
| Report text format (`format_report`) | Exact multi-line header + `- Name (Dept): 76.0 [PASS]` | Exact same output string using f-strings | Yes (exact match) |
| Boolean `score=True` edge case | Treated `True` as `1.0` (`FAIL`) | Safely rejected as invalid non-numeric boolean | Improved safely |
| Invalid `dept_filter=123` | Raised `AttributeError` on `.strip()` | Raises clear `TypeError` | Improved safely |
