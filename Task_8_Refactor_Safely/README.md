# Task 8: Refactor Safely (Daily Task Manager)

## What the Project Does
This project implements a beginner-friendly **Daily Task Manager** in Python. It allows users and callers to:
- Add daily tasks with a title, priority (`low`, `medium`, `high`), and category.
- Mark tasks as completed (`done`).
- Update a task's priority or delete a task by ID.
- List all tasks, filter tasks by priority, or fetch pending tasks.
- Generate a daily summary showing total, completed, pending, and priority-level counts.

---

## What Refactoring Means
**Refactoring** is the practice of restructuring existing code to improve its readability, maintainability, and design **without changing its external behavior**. Automated unit tests act as a safety net so developers can verify after every small change that nothing broke.

---

## Problems in the Original Code (`messy_task_manager.py`)
The original ~156-line implementation worked functionally, but suffered from several common code smells:
1. **God Function (`do_task_stuff`)**: A single large `if/elif` block handled 8 different operations (`add`, `done`, `del`, `update_priority`, `list`, `pending`, `summary`, `clear`).
2. **Cryptic Names**: Variables like `db`, `c`, `a`, `b`, `c_id`, `d_val`, `x`, `f`, `tot`, and `dn` forced readers to guess their purpose.
3. **Code Duplication**: Priority validation and task-ID search loops were copy-pasted across multiple branches.
4. **Magic Strings**: Values like `"low"`, `"medium"`, `"high"`, and `"general"` were repeated inline instead of defined as constants.
5. **Weak Error Messages & Missing Docstrings**: Errors returned vague text (`"bad id"`, `"bad priority"`) and functions lacked documentation.
6. **Mixed Formatting & I/O**: Display formatting lived directly inside `show_all()`.

---

## How the Code Was Refactored (`task_manager.py`)
1. **Single Responsibility Principle (SRP)**: Split the monolithic `do_task_stuff` function into focused functions (`add_task`, `complete_task`, `delete_task`, `update_task_priority`, `list_tasks`, `get_pending_tasks`, `get_daily_summary`, `clear_tasks`).
2. **Code Reusability (DRY)**: Extracted shared helpers `validate_title`, `validate_priority`, `validate_category`, `validate_task_id`, `find_task_index`, and `build_task_record`.
3. **Meaningful Naming & Constants**: Defined `VALID_PRIORITIES`, `DEFAULT_PRIORITY`, and `DEFAULT_CATEGORY`, and renamed variables clearly (`task_index`, `normalized_priority`, `clean_title`).
4. **Clear Error Handling**: Raised descriptive `ValueError` messages for empty titles, invalid priorities, non-positive IDs, boolean IDs, and missing tasks.
5. **Separated Formatting**: Extracted `format_task_line(task)` from `show_all()`.

---

## Before-and-After Code Organization

| Aspect | Before (`messy_task_manager.py`) | After (`task_manager.py`) |
| --- | --- | --- |
| Core Architecture | 1 giant `do_task_stuff` dispatcher + thin wrappers | Independent, single-purpose public and helper functions |
| Validation | Repeated inline `if` blocks in 4 places | 4 reusable validation helpers |
| Task Lookup | 3 duplicated `for i in range(len(db))` loops | 1 shared `find_task_index(task_id)` helper |
| Variable Naming | `db`, `c`, `a`, `b`, `x`, `f`, `tot`, `dn` | `_tasks`, `_next_task_id`, `clean_title`, `task_index` |
| Documentation | Minimal comments, no docstrings | Module and function docstrings + type hints |

---

## Files Included
- [`messy_task_manager.py`](./messy_task_manager.py) — Deliberately unstructured ~156-line baseline version.
- [`task_manager.py`](./task_manager.py) — Cleanly refactored version following SRP and DRY principles.
- [`test_task_manager.py`](./test_task_manager.py) — `unittest` suite covering normal behavior and wrong-input edge cases.
- [`refactoring_notes.md`](./refactoring_notes.md) — Step-by-step refactoring log and suggested Git commit messages.
- [`test_results.txt`](./test_results.txt) — Recorded test outputs before and after refactoring.

---

## How to Execute the Application

From inside the `Task_8_Refactor_Safely` directory:

```powershell
# Run the refactored application demo
python task_manager.py

# Run the original messy application demo
python messy_task_manager.py
```

---

## How to Run Unit Tests

```powershell
# Run unit tests against the refactored module (default)
python -m unittest test_task_manager.py -v

# Run the exact same unit tests against the original messy module
$env:TASK_MANAGER_TARGET="messy"; python -m unittest test_task_manager.py -v; Remove-Item Env:TASK_MANAGER_TARGET
```

---

## Test Results
Both the baseline (`messy_task_manager.py`) and refactored (`task_manager.py`) versions passed **10 / 10** unit tests, including wrong-input tests for empty/non-string titles, invalid priorities, and invalid or missing task IDs. Full logs are stored in [`test_results.txt`](./test_results.txt).

---

## What I Learned
- Writing unit tests **before** refactoring creates a reliable safety net that catches regressions immediately.
- Breaking a monolithic function into small, single-purpose helpers removes duplication and makes bugs much easier to spot.
- Meaningful variable names and explicit validation helpers reduce cognitive load without changing how the program behaves for callers.
