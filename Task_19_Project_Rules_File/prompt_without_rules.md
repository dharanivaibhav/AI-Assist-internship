# Coding Request Without Project Rules (Task 19)

## Sample Prompt Sent Without `AGENTS.md`
```text
Add a search_tasks and priority filter feature to a Python Daily Task Manager,
and write tests for it.
```

---

## Simulated AI Output Without Project Instructions
```python
import pytest

tasks = []

def searchTasks(q=""):
    try:
        return [t for t in tasks if q.lower() in t["title"].lower()]
    except:
        return []

def filterByPriority(p="urgent"):
    return [t for t in tasks if t["priority"] == p]

def test_search():
    tasks.append({"id": 1, "title": "Buy milk", "priority": "urgent"})
    assert len(searchTasks("milk")) == 1
```

---

## Expected Problems & Inconsistencies Without `AGENTS.md`
1. **Wrong Technology Stack / Unapproved Dependency:** Imported `pytest` instead of using Python's built-in `unittest` module in `test_main.py`.
2. **Broken Naming Conventions:** Used `camelCase` (`searchTasks`, `filterByPriority`) and cryptic single-letter parameters (`q`, `p`, `t`) instead of project `snake_case`.
3. **Broken Architecture:** Used module-level global `tasks = []` instead of methods on `DailyTaskManager`.
4. **Unsafe Error Handling:** Used a bare `except:` returning `[]` silently instead of raising `TaskValidationError` on invalid input (`q=123`).
5. **Invalid Priority Defaults:** Invented `"urgent"` priority instead of `VALID_PRIORITIES = ("low", "medium", "high")`.
6. **Missing Docstrings & Shallow Copies:** Omitted docstrings, type hints, and `dict(task)` defensive copying.
