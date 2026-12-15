# Diff & Code Change Review (Task 13)

This review explains the key design choices and changes made when implementing [`main.py`](./main.py) and [`tests/test_main.py`](./tests/test_main.py).

---

## Key Code Changes & Why Each Was Necessary

| File / Area | Change Implemented | Why It Was Necessary |
| --- | --- | --- |
| `main.py` (`VALID_FILTERS` & `_validate_status_filter`) | Centralized filter validation in one helper called by both `filter_tasks` and `search_tasks`. | Avoids duplicating filter checks and ensures invalid values like `"archived"` or `123` fail consistently with a clear `ValueError`. |
| `main.py` (`complete_task`) | Checked `isinstance(task_id, bool)` before `isinstance(task_id, int)`. | In Python, `bool` subclasses `int` (`True == 1`), so without this guard `complete_task(True)` would silently update task `#1`. |
| `main.py` (`add_task`, `view_tasks`, `filter_tasks`) | Returned `dict(task)` copies instead of direct references into `self._tasks`. | Prevents callers or UI code from mutating internal records outside `StudentTaskManager` methods. |
| `main.py` (`search_tasks`) | Reused `self.filter_tasks(status_filter)` before applying the keyword check. | Keeps search and status filtering unified so empty keywords (`"   "`) still respect the chosen status filter (`"pending"`, `"completed"`, or `"all"`). |
| `tests/test_main.py` | Added 7 `unittest` test cases covering happy paths, empty search, combined search+filter, and invalid inputs. | Verifies every requirement in `agent_plan.md` automatically in `0.001s`. |
