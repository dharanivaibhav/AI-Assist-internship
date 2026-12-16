# AGENTS.md — Project Instructions for AI Coding Agents

## 1. Project Overview
This folder contains a beginner-friendly **Daily Task Manager** written in Python. It provides clean, testable task management operations (`add_task`, `list_tasks`, `complete_task`, `delete_task`, `search_tasks`, `get_summary`) with strict input validation and zero external dependencies.

---

## 2. Technology Stack
- **Language:** Python 3
- **Standard Library Modules:** `typing`, `unittest`
- **External Dependencies:** None (do not introduce Flask, FastAPI, pandas, or third-party packages)

---

## 3. Project Folder Structure
```text
Task_19_Project_Rules_File/
├── AGENTS.md
├── README.md
├── main.py
├── test_main.py
├── prompt_without_rules.md
├── prompt_with_rules.md
├── output_comparison.md
├── project_structure.md
└── rules_analysis.md
```
Keep all Python code inside `main.py` and all unit tests inside `test_main.py`.

---

## 4. Python Version Requirements
- Target **Python 3.10+** (verified on Python `3.14.4`).
- Use standard `typing` annotations compatible with Python 3.10+.

---

## 5. Installation Commands
No third-party packages are required. Verify Python availability from `Task_19_Project_Rules_File`:
```powershell
python --version
```

---

## 6. Execution Commands
Run the Daily Task Manager demonstration from `Task_19_Project_Rules_File`:
```powershell
python -B main.py
```

---

## 7. Testing Commands
Run the complete `unittest` suite from `Task_19_Project_Rules_File`:
```powershell
python -B -m unittest test_main.py -v
```

---

## 8. Coding Standards
- Follow PEP 8 formatting (4-space indentation, clear blank lines, readable line lengths <= 100 chars).
- Keep functions small and single-purpose (Single Responsibility Principle).
- Return shallow copies (`dict(task)`) of stored task dictionaries so callers cannot mutate internal state.
- Reject `bool` values when validating integer task IDs (`isinstance(task_id, bool)`).
- Never use bare `except:` blocks or mutable default arguments (`def fn(x=[])`).

---

## 9. Naming Conventions
- **Classes:** `PascalCase` (`DailyTaskManager`, `TaskValidationError`, `TaskNotFoundError`)
- **Functions & Methods:** `snake_case` (`add_task`, `complete_task`, `search_tasks`, `get_summary`)
- **Variables:** Descriptive `snake_case` (`clean_title`, `normalized_priority`, `matching_tasks`)
- **Constants:** `UPPER_SNAKE_CASE` (`VALID_PRIORITIES`, `DEFAULT_PRIORITY`)

---

## 10. Error Handling Guidelines
- Raise `TaskValidationError` (subclass of `ValueError`) for empty titles, non-string inputs, invalid priorities, or non-positive/boolean IDs.
- Raise `TaskNotFoundError` (subclass of `LookupError`) when a requested `task_id` does not exist.
- Never silently swallow exceptions or return `None` when validation fails.

---

## 11. Documentation Requirements
- Every module, class, and public method must have a concise docstring explaining its purpose.
- Update `README.md` whenever CLI commands, public methods, or tests change.

---

## 12. Security Requirements
- Use only clearly fictional sample task data in demos and tests.
- Never include real personal information, passwords, API keys, tokens, or secret files.
- Do not use `eval()`, `exec()`, or shell-command execution on user input.

---

## 13. Things the AI Agent Must Never Do
- **Never** modify files outside `Task_19_Project_Rules_File/`.
- **Never** add third-party dependencies (e.g., `pytest`, `requests`, `pydantic`) without explicit approval.
- **Never** change public method signatures (`add_task`, `list_tasks`, `complete_task`, `delete_task`, `search_tasks`, `get_summary`) in breaking ways.
- **Never** commit `__pycache__` or `.pyc` files, and never claim tests passed without running `python -B -m unittest test_main.py -v`.
