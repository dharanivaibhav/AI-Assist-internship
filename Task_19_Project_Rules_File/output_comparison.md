# Output Comparison: Without Rules vs. With `AGENTS.md` (Task 19)

| Aspect | Output Without `AGENTS.md` | Output With `AGENTS.md` | Improvement Observed |
| --- | --- | --- | --- |
| **Architecture** | Global `tasks = []` list with standalone functions | Methods inside `DailyTaskManager` in `main.py` | Matches existing codebase structure cleanly. |
| **Dependencies & Tests** | Added `import pytest` inside the code file | Uses built-in `unittest` in `test_main.py` (`4 / 4` pass) | Zero external dependencies; clean separation of source and tests. |
| **Naming Conventions** | `searchTasks`, `filterByPriority`, `q`, `p`, `t` | `search_tasks`, `list_tasks`, `cleaned_keyword`, `target_priority` | Consistent `snake_case` and descriptive identifiers. |
| **Error Handling** | Bare `except:` swallowing errors silently | Explicit `TaskValidationError` & `TaskNotFoundError` | Predictable, debuggable failures on wrong inputs. |
| **Domain Constraints** | Invented `"urgent"` priority | Validated against `VALID_PRIORITIES = ("low", "medium", "high")` | Prevents invalid domain states. |
| **Documentation & Safety** | No docstrings, no type hints, mutable references | Docstrings, `typing` hints, `dict(task)` defensive copies | Production-quality clarity and data safety. |
