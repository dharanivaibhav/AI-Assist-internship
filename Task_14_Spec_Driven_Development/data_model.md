# Data Model Specification (Task 14)

The Student Task Management System persists tasks in a single SQLite table named `tasks`.

## `tasks` Table Schema

| Field Name | SQLite Type | Constraints | Description |
| --- | --- | --- | --- |
| `task_id` | `INTEGER` | `PRIMARY KEY AUTOINCREMENT` | Unique numeric task identifier |
| `title` | `TEXT` | `NOT NULL` | Task title (1–120 characters) |
| `description` | `TEXT` | `NOT NULL DEFAULT ''` | Optional detailed notes (0–500 characters) |
| `status` | `TEXT` | `NOT NULL DEFAULT 'pending'` | Allowed values: `'pending'`, `'in_progress'`, `'completed'` |
| `created_date` | `TEXT` | `NOT NULL` | ISO-8601 date string (`YYYY-MM-DD`, UTC) assigned on creation |

## Python Dictionary Representation
Every public method returns task records as dictionaries with these exact keys:
```python
{
    "task_id": 1,
    "title": "Submit Python Assignment",
    "description": "Complete spec-driven development task",
    "status": "pending",
    "created_date": "2026-12-15",
}
```
