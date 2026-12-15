# Implementation Notes: Student Task Manager with Search & Filters (Task 13)

This document explains how each feature planned in [`agent_plan.md`](./agent_plan.md) was implemented inside [`main.py`](./main.py).

---

## 1. Task Storage & Creation (`add_task`, `view_tasks`, `complete_task`)
- `StudentTaskManager` stores tasks in memory as a list of dictionaries (`_tasks`) with an auto-incrementing `_next_id`.
- `add_task(title, course="General", completed=False)` trims whitespace, verifies `title` and `course` are non-empty strings, verifies `completed` is a boolean, and returns a shallow copy (`dict(task_record)`) so callers cannot mutate internal state directly.
- `view_tasks()` returns `[dict(task) for task in self._tasks]`.
- `complete_task(task_id)` validates `task_id` as a positive integer (explicitly rejecting booleans since `isinstance(True, int)` is `True` in Python) and sets `"completed": True`.

## 2. Status Filtering (`filter_tasks`)
- Allowed filters are defined once in `VALID_FILTERS = ("all", "pending", "completed")`.
- `_validate_status_filter(status_filter)` validates string type, strips whitespace, lowercases the value, and raises `ValueError` for unsupported filter strings.
- `"all"` returns all tasks; `"completed"` filters `task["completed"] is True`; `"pending"` filters `task["completed"] is False`.

## 3. Title Search & Empty Search Handling (`search_tasks`)
- `search_tasks(keyword="", status_filter="all")` validates `keyword` is a `str`, first applies `self.filter_tasks(status_filter)`, and then checks `cleaned_keyword in str(task["title"]).lower()`.
- If `keyword` is empty or whitespace-only (`""` or `"   "`), it returns all tasks matching the active `status_filter`.

## 4. Sample Data & Demo Runner (`load_sample_tasks`, `run_demo`)
- `load_sample_tasks()` inserts five fictional student tasks across `CS101`, `DB105`, `SE201`, and `INT100`.
- `run_demo()` prints the full list, a partial keyword search (`"python"`), a `"completed"` filter view, an empty search combined with `"pending"`, and catches a `ValueError` for an invalid `"archived"` filter.
