# Step-by-Step Refactoring Notes (Task 8)

This document records the staged refactoring workflow used to transform `messy_task_manager.py` into `task_manager.py` without breaking existing functionality.

---

## Stage 1: Create Baseline Code & Safety-Net Unit Tests

### Actions Taken
1. Built `messy_task_manager.py` (~156 lines) as a working Daily Task Manager with deliberate code smells:
   - One large multi-purpose function (`do_task_stuff(mode, a, b, c_id, d_val)`) handling 8 unrelated operations.
   - Cryptic parameter and variable names (`db`, `c`, `a`, `b`, `c_id`, `d_val`, `x`, `f`, `lst`, `tot`, `dn`, `pd`).
   - Repeated priority-validation logic across `add`, `update_priority`, and `list` branches.
   - Repeated task-ID validation and linear-search loops across `done`, `del`, and `update_priority`.
   - Inline formatting mixed directly inside `show_all()`.
2. Created `test_task_manager.py` with 10 `unittest` test cases covering happy paths, defaults, filtering, summary calculations, and wrong-input error handling.
3. Ran the full test suite against `messy_task_manager.py` (`Ran 10 tests ... OK`).

### Suggested Git Commit Message
```text
feat(task-8): add baseline messy daily task manager and unit test suite
```

---

## Stage 2: Extract Constants & Input Validation Helpers

### Actions Taken
1. Replaced magic strings (`"low"`, `"medium"`, `"high"`, `"general"`) with module constants: `VALID_PRIORITIES`, `DEFAULT_PRIORITY`, and `DEFAULT_CATEGORY`.
2. Extracted dedicated validation functions following the Single Responsibility Principle:
   - `validate_title(title)`
   - `validate_priority(priority)`
   - `validate_category(category)`
   - `validate_task_id(task_id)`
3. Replaced the generic `"bad title"` / `"bad priority"` / `"bad id"` messages with clear, descriptive `ValueError` messages.
4. Re-ran `python -m unittest test_task_manager.py -v` -> all 10 tests passed.

### Suggested Git Commit Message
```text
refactor(task-8): extract constants and reusable input validation helpers
```

---

## Stage 3: Extract Lookup & Task-Creation Helpers

### Actions Taken
1. Eliminated the three duplicated `for i in range(len(db))` lookup loops by creating `find_task_index(task_id)`.
2. Extracted `build_task_record(task_id, title, priority, category)` so task dictionary construction exists in a single place.
3. Replaced cryptic global variables (`db`, `c`) with descriptive private module variables (`_tasks`, `_next_task_id`).
4. Re-ran `python -m unittest test_task_manager.py -v` -> all 10 tests passed.

### Suggested Git Commit Message
```text
refactor(task-8): extract task lookup and record builder helpers
```

---

## Stage 4: Decompose Monolithic Function & Separate Formatting

### Actions Taken
1. Removed `do_task_stuff(...)` completely and moved each responsibility into its own focused function:
   - `add_task`
   - `complete_task`
   - `delete_task`
   - `update_task_priority`
   - `list_tasks`
   - `get_pending_tasks`
   - `get_daily_summary`
   - `clear_tasks`
2. Simplified `get_daily_summary()` using comprehensions and `sum()` instead of manual counters (`tot`, `dn`, `pd`, `hi`, `md`, `lw`).
3. Separated task string formatting (`format_task_line(task)`) from printing (`show_all()`).
4. Added clear docstrings and type annotations to every function.
5. Re-ran `python -m unittest test_task_manager.py -v` and recorded the results in `test_results.txt` -> all 10 tests passed.

### Suggested Git Commit Message
```text
refactor(task-8): decompose monolith into clean functions and update docs
```
