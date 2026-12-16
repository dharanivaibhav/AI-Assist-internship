# Coding Request Following `AGENTS.md` (Task 19)

## Sample Prompt Sent With `AGENTS.md`
```text
Read AGENTS.md in Task_19_Project_Rules_File first and follow every rule strictly.
Add `search_tasks(keyword: str = "")` and priority filtering in `list_tasks(priority=None)`
to `DailyTaskManager` in `main.py`, and add `unittest` coverage in `test_main.py`.
Run `python -B -m unittest test_main.py -v` after editing.
```

---

## Rule-Aligned Implementation Produced in `main.py`
```python
def list_tasks(self, priority: Optional[str] = None) -> List[Dict[str, object]]:
    """Return copies of all tasks, optionally filtered by priority."""
    if priority is None:
        return [dict(task) for task in self._tasks]
    target_priority = self._validate_priority(priority)
    return [dict(task) for task in self._tasks if task["priority"] == target_priority]

def search_tasks(self, keyword: str = "") -> List[Dict[str, object]]:
    """Search tasks by case-insensitive partial title match."""
    if not isinstance(keyword, str):
        raise TaskValidationError("Search keyword must be a string.")
    cleaned_keyword = keyword.strip().lower()
    if not cleaned_keyword:
        return self.list_tasks()
    return [
        dict(task)
        for task in self._tasks
        if cleaned_keyword in str(task["title"]).lower()
    ]
```

---

## Rules Satisfied Automatically
- Placed inside `DailyTaskManager` in `main.py`, tests inside `test_main.py`.
- Used `snake_case`, type hints, and concise docstrings.
- Reused `_validate_priority()` enforcing `("low", "medium", "high")`.
- Raised `TaskValidationError` for non-string `keyword` instead of bare `except:`.
- Returned defensive shallow copies (`dict(task)`).
- Tested with built-in `unittest` (`python -B -m unittest test_main.py -v`) with zero external installs.
