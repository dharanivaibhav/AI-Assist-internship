# AI Code Review Comments (Task 18)

Below are the simulated AI reviewer comments generated for Pull Requests 1, 2, and 3—including accurate findings as well as noisy/unnecessary suggestions for evaluation.

---

## PR #1 (`grades.py`) — AI Review Output
- **[Valid]** `calculate_average_grade([])` will raise `ZeroDivisionError` when `scores` is empty; add a guard before dividing.
- **[Valid]** `submit_grade` should validate that `student_name` is non-empty and `score` falls within `0–100`.
- **[Unnecessary / Over-engineered]** *"Convert `grade_book` to an async SQLAlchemy ORM repository with Pydantic v2 schemas and a background Celery queue."* -> Overkill for a 15-line classroom utility module.
- **[Missed by AI]** Did not notice that `isinstance(True, (int, float))` evaluates to `True` in Python (`bool` is a subclass of `int`), nor that mutating a module-level global `grade_book` makes unit tests interfere with each other.

---

## PR #2 (`storage.py`) — AI Review Output
- **[Valid]** Bare `except:` in `load_tasks` catches `KeyboardInterrupt` and `JSONDecodeError` silently; catch specific exceptions (`FileNotFoundError`) instead.
- **[Valid]** `save_report` opens a file without a `with` context manager and uses single-letter variable names (`fp`, `d`, `f`, `x`).
- **[Incorrect / Misleading]** *"Use `open(path, 'r', encoding='latin-1')` to avoid decode errors."* -> Wrong! `latin-1` silently corrupts UTF-8 characters; `utf-8` is the right encoding.
- **[Missed by AI]** Did not flag that `save_report` omits `encoding="utf-8"` on write (which causes Windows `cp1252` failures on Unicode titles), and did not mention the missing unit tests.

---

## PR #3 (`helpers.py`) — AI Review Output
- **[Valid]** `find_common_students` uses an $O(N \times M)$ nested loop; convert `group_b` to a `set` for $O(N + M)$ lookup.
- **[Valid]** `normalize_tag` lacks a type/blank check.
- **[Unnecessary]** *"Rewrite `find_common_students` using NumPy `np.intersect1d` for better speed."* -> Adds a heavy external dependency when Python's built-in `set` already solves it cleanly.
- **[Missed by AI]** Completely missed the classic Python **mutable default argument bug** (`existing_tags=[]`) in `add_tag()`, which causes cross-call state leakage!
