# My Independent Code Review (Task 18)

These findings were written independently by inspecting each PR's diff, edge cases, Python semantics, and testability.

---

## My Review of PR #1 (`grades.py`)
1. **Input Validation Gaps:** `student_name` can be blank/whitespace or `None`; `score` lacks numeric range (`0–100`) and `isinstance(score, bool)` checks (because `True` behaves like `1` in Python!).
2. **Error Handling:** `calculate_average_grade([])` crashes with `ZeroDivisionError`. Should raise a descriptive `ValueError`.
3. **Maintainability & State:** Using a module-level global `grade_book` couples all callers together; passing `grade_book` as a parameter (and returning a copy) makes testing isolated and predictable.
4. **Missing Tests:** Needs unit tests for empty list, negative/`>100` scores, `bool` input, and blank names.

---

## My Review of PR #2 (`storage.py`)
1. **Silent Data-Loss Risk:** Bare `except:` hides corrupted JSON (`json.JSONDecodeError`) and returns `[]`, which can trick a caller into overwriting the user's tasks file with an empty list. Only `FileNotFoundError` should return `[]`.
2. **Resource Leak & Encoding Bug:** `save_report` must use `with open(file_path, "w", encoding="utf-8")` so the file closes even on exceptions and supports UTF-8 characters on Windows.
3. **Readability:** Replace `fp`, `d`, `f`, `res`, `x` with descriptive names (`file_path`, `tasks`, `handle`) and merge the two loops into one list comprehension.
4. **Missing Tests:** Add tests for missing files, malformed JSON (confirming it raises rather than hiding errors), and Unicode titles.

---

## My Review of PR #3 (`helpers.py`)
1. **Critical Bug — Mutable Default Argument:** `def add_tag(tag, existing_tags=[])` shares one list across all default calls. Replace with `existing_tags=None` and initialize `[]` inside the function.
2. **Performance & Duplicate Bug:** `find_common_students` is $O(N \times M)$ and produces duplicate results when inputs have repeated entries. Use a `set` for `group_b` plus a `seen` set to preserve order without duplicates.
3. **Validation & Tests:** Reject blank or non-string tags in `normalize_tag`, and add unit tests calling `add_tag` twice in sequence to prove state does not leak.
