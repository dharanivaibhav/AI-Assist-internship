# Original Code Analysis (Task 24)

> **Origin Note:** `legacy_version/legacy_module.py` is a **synthetic sample legacy-style Python module** created for educational practice (not copied from an external open-source project).

## Original Functionality
1. Accepts a list of student record dictionaries (`name`, `department`, `score`) and an optional `dept_filter`.
2. Skips malformed or blank records silently and classifies scores `>= 50.0` as `"PASS"` and `< 50.0` as `"FAIL"`.
3. Computes `count`, `average` (rounded to 2 decimal places), `passed`, `failed`, and normalized `students` list.
4. Formats a multi-line summary string via `format_report(summary)`.

## Limitations Identified in the Legacy Code
1. **Global Mutable State (`LAST_SUMMARY`):** Makes concurrent or repeated calls interfere with shared module state.
2. **Bare `except:` Block:** Silently swallows `KeyboardInterrupt`, `SystemExit`, and unexpected bugs instead of catching specific exceptions (`KeyError`, `TypeError`, `ValueError`).
3. **Old Index-Loop Pattern (`for i in range(len(records)):`):** Unidiomatic in Python compared to iterating items directly.
4. **Legacy `%` Formatting & Cryptic Names:** Uses `r`, `nm`, `dp`, `sc`, `st`, `lst`, `tot`, `p_cnt`, `f_cnt`, `res`, and `%` formatting instead of descriptive names and f-strings.
5. **Missing Type Hints, Docstrings, and Edge Guards:** Accepts boolean `score` values (`True` -> `1.0`) and lacks explicit type hints or docstrings.
